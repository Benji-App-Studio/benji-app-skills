# Build and submit an Expo app with EAS

This is a procedure for the user's coding agent, for apps built with Expo (React Native). Native Swift apps use
the document [skill-asc-release](skill-asc-release.md) instead. The App Store side after the upload (listing, App Review) is the same, so
read [skill-app-store-listing](skill-app-store-listing.md) and [skill-asc-release](skill-asc-release.md) for those steps.

Commands were checked against eas-cli 24.7.0 (`eas --version`). The `eas.json` field names come from the eas-cli
schema on its main branch, which is newer. If the user's version differs, run `eas COMMAND --help` and follow it.

## Rules for the agent

- **The user signs in, not you.** `eas login` asks for their Expo password; they run it in their own terminal.
  Check who is signed in with `eas whoami` (read-only).
- **Never print secrets.** Do not run `eas env:list --include-sensitive`, `--include-file-content`, or any command
  that pulls secret values into the chat or into a file you then read. Do not read `.p8`, `.p12`, keystore or
  provisioning files. Refer to them by path only.
- **STOP** before:
  - `eas build` on EAS servers. Cloud builds use the user's build quota and can cost money on paid plans.
    Say which platform and profile you will build.
  - Any `eas credentials` change (creating certificates, profiles or API keys changes their Apple account).
  - `eas submit` (it uploads to App Store Connect).
  - `eas init` (it creates a project on their Expo account).
- Read-only commands you can run freely: `eas whoami`, `eas config`, `eas diagnostics`, `eas build:list`,
  `eas build:version:get`, `eas submit:list`, `eas --help`.

## Prerequisites

- Node and the project's dependencies installed. eas-cli installed (`npm install -g eas-cli`); `eas --version`
  prints a version.
- An Expo account (the user's), and for iOS an Apple Developer Program membership.
- `app.json` or `app.config.*` has a unique `ios.bundleIdentifier` (and `android.package` for Android). It must
  match the App Store Connect app record.
- The app record exists in App Store Connect (create it in the browser, or let `eas submit` offer to).

## Step 1: link the project

**STOP**, then the user runs (or approves you running):

```sh
eas login        # the user runs this themselves
eas whoami
eas init         # creates or links the EAS project; writes the project ID into app config
```

**Check:** `eas whoami` shows the user's account, and the app config now has an EAS project ID.

## Step 2: eas.json profiles

Create the file with `eas build:configure -p ios` (or `-p all`), then shape it like this:

```json
{
  "cli": {
    "appVersionSource": "remote"
  },
  "build": {
    "development": {
      "developmentClient": true,
      "distribution": "internal"
    },
    "preview": {
      "distribution": "internal"
    },
    "production": {
      "autoIncrement": true
    }
  },
  "submit": {
    "production": {
      "ios": {
        "ascAppId": "APP_STORE_CONNECT_APP_ID"
      }
    }
  }
}
```

What each part does:

- **development**: a dev client build for daily work on a device; installs outside the App Store.
- **preview**: an internal build for testers you register; no store review.
- **production**: the store build. `autoIncrement` raises the build number on every build.
- **`appVersionSource: "remote"`**: EAS keeps the build number on its servers, so two machines never upload the same
  number. The user-facing version (`expo.version` in app config) is still yours to bump for each release.
  Read-only check: `eas build:version:get -p ios -e production`.
- **`ascAppId`**: the numeric Apple ID of the app (App Store Connect, App Information). Not a secret. It lets
  `eas submit` skip the "find or create app" step.

Validate the result without building: `eas config -p ios -e production`.

## Step 3: signing credentials

Let EAS manage iOS signing (certificates and provisioning profiles). It is the least error-prone path.

**STOP.** The first iOS build, or `eas credentials -p ios`, asks to sign in to the Apple Developer account and
offers to create a distribution certificate and provisioning profile. The user does this in their own terminal
and types their Apple password only into that prompt.

For submissions, the cleanest setup is an **App Store Connect API key stored in EAS** (`eas credentials -p ios`,
then the App Store Connect API key option). EAS can generate one for the user, or they can upload one they made
(see the document skill-asc-setup). Then nothing key-related lives in the repo.

If the user prefers a key file on disk instead, `eas.json` can point at it with `ascApiKeyPath`, `ascApiKeyId`
and `ascApiKeyIssuerId` in the submit profile. In that case:

- the path must be **outside the repository**, or gitignored and confirmed with `git check-ignore -v PATH`;
- `ascApiKeyPath` and `ascApiKeyId` must both be set (the issuer ID too for team keys), or eas submit falls back to
  prompting;
- eas-cli also reads the environment variables `EXPO_ASC_API_KEY_PATH`, `EXPO_ASC_KEY_ID` and `EXPO_ASC_ISSUER_ID`,
  which the user sets in their own shell profile.

**Check:** the user runs `eas credentials -p ios` themselves and confirms a distribution certificate and
provisioning profile are listed. It is an interactive menu that can also create, replace or remove credentials, so
you do not drive it. Never export or download the files.

## Step 4: build

Start with a preview or development build to catch problems cheaply. **STOP** before each cloud build. Then:

```sh
eas build -p ios -e preview
eas build -p ios -e production
```

Useful flags (from `eas build --help`):

- `--local` builds on this Mac instead of EAS servers (needs Xcode; no build quota used).
- `--clear-cache` when a dependency change does not seem to take effect.
- `-m "message"` labels the build.
- `--auto-submit` (`-s`) submits automatically when the build finishes, using the submit profile with the same
  name. That is a submission, so only with the user's yes.
- `--freeze-credentials` stops a non-interactive build from changing credentials.

Watch progress in the terminal or read-only with `eas build:list -p ios --limit 5`.

**Check:** the build finishes with status "finished". If it fails, read the build log section that failed (install
dependencies, prebuild, Xcode build) and fix that, rather than rebuilding blindly.

## Step 5: submit to App Store Connect (TestFlight)

**STOP.** Say which build (number and version) goes to Apple. Then:

```sh
eas submit -p ios -e production --latest --what-to-test "New onboarding and paywall"
```

- `--latest` picks the most recent build; `--id BUILD_ID` or `--path app.ipa` pick another.
- `-g GROUP` adds the build to internal TestFlight groups.
- Check status read-only with `eas submit:list -p ios`.

`eas submit` uploads the build to App Store Connect. It does **not** send the app to App Review. After processing
(often 5 to 30 minutes) the build appears in TestFlight. External testing, the listing and the App Review
submission follow the document [skill-asc-release](skill-asc-release.md), from its TestFlight step on.

## Step 6: Android (if the user ships it)

- First upload to Google Play must be done by hand in the Play Console; after that `eas submit -p android` works.
- Play submissions need a Google service account key. The user creates and stores it; it is referenced by path
  (`serviceAccountKeyPath` in the android submit profile) or held in EAS credentials. Never read or print it.

## Common failures

- **Bundle identifier mismatch** between app config and App Store Connect: fix app config, rebuild.
- **Build number already used**: switch to `appVersionSource: "remote"` with `autoIncrement`, or bump by hand with
  `eas build:version:set` (asks first).
- **Missing compliance** in TestFlight: if the app uses no custom encryption, set
  `ios.config.usesNonExemptEncryption: false` in app config for future builds (only if true).
- **Purchases not loading in TestFlight**: Paid Apps agreement, product IDs and sandbox account; see the document
  [skill-asc-subscriptions](../../benji-money/references/skill-asc-subscriptions.md).

## Done when

- `eas.json` has the three profiles and is committed (it contains no secrets).
- A production build finished and, with the user's approval, was submitted and appears in TestFlight.
