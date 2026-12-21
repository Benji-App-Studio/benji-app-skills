# Release with asc: build upload, TestFlight, then App Review

This is a procedure for the user's coding agent. It assumes the document [skill-asc-setup](skill-asc-setup.md) is done: `asc` is
installed, a profile is active, and you know the app's numeric App ID (written below as `APP_ID`).

Commands were checked against `asc` 6.3.0. Before each new command, run it with `--help` once if the installed
version differs, and follow the help where it disagrees with this page.

## Rules for the agent

- Never print or read secrets. Do not read the `.p8` key file or any `.asc/config.json`. Never pass
  `--include-sensitive` (it prints values such as demo account passwords).
- Use `asc --read-only ...` for every look-around and check command. Drop `--read-only` only for the step the
  user just approved.
- **STOP** marks a point where you explain what will happen and wait for a clear yes. That covers uploads, adding
  testers, sending a build to Beta App Review, creating a version and submitting for App Review.
- Prefer `--dry-run` where a command offers it, and show the user the plan first. Note that
  `asc builds upload --dry-run` still reserves upload slots on Apple's side; it does not upload the file, but it
  is not a pure read.

## The numbers that trip people up

- **Version** (`CFBundleShortVersionString`, "Marketing version" in Xcode) is what users see, such as `1.2.0`. One
  App Store version can receive many builds.
- **Build number** (`CFBundleVersion`, "Build" in Xcode) must go up for every upload of the same version. Apple
  rejects a duplicate.
- Rule of thumb: a new feature release bumps the version; every upload bumps the build number.

Read-only helpers:

```sh
asc --read-only builds next-build-number --app APP_ID --version 1.2.0 --platform IOS
asc --read-only builds list --app APP_ID --output table
asc --read-only versions list --app APP_ID --output table
```

To change the numbers in the Xcode project (this edits local files, which is fine, but tell the user):

```sh
asc xcode version view
asc xcode version bump --type patch
asc xcode version edit --version 1.2.0 --build-number 42
```

**Check:** the build number you are about to upload is higher than every existing build for that version.

## Step 1: pre-flight on the code

Before archiving, confirm with the user:

- The app runs on a real device or the simulator with no debug-only flags left on (test servers, debug menus,
  logging of user data).
- The bundle ID in Xcode matches the app record in App Store Connect.
- Purchases point at the production configuration (sandbox testers still work on TestFlight).
- Analytics are not tagging these users as debug, or the dashboards will be polluted.

## Step 2: archive and export (local Mac)

Archiving and exporting are local and cost nothing, so you can run them once the user agrees to a release:

```sh
asc xcode archive --workspace App.xcworkspace --scheme App --archive-path .asc/artifacts/App.xcarchive
asc xcode export --archive-path .asc/artifacts/App.xcarchive --ipa-path .asc/artifacts/App.ipa
```

Use `--project App.xcodeproj` instead of `--workspace` if there is no workspace. Add `.asc/artifacts/` to
`.gitignore`.

If signing fails, stop and show the user the error. Fixing certificates or profiles changes their Apple account,
so explain the fix and let them approve it.

**Check:** the `.ipa` exists. Its size is reasonable for the app.

## Step 3: upload the build

**STOP.** Uploading sends the build to Apple. Tell the user the version and build number you will upload.

```sh
asc builds upload --app APP_ID --ipa .asc/artifacts/App.ipa --wait
```

`--wait` keeps the command running until Apple finishes processing. Processing often takes 5 to 30 minutes. If
you did not wait, use:

```sh
asc --read-only builds wait --app APP_ID --latest --timeout 30m
asc --read-only builds info --app APP_ID --latest
```

`builds wait` exits 0 when the build is VALID and non-zero when processing failed.

**Export compliance.** Most apps that only use HTTPS and the system's encryption are exempt. If the build shows
"Missing Compliance", ask the user whether the app uses any custom or non-exempt encryption. If they confirm it
does not, then, with their OK:

```sh
asc builds update --app APP_ID --latest --uses-non-exempt-encryption=false
```

A permanent fix is setting `ITSAppUsesNonExemptEncryption` to `NO` in Info.plist, again only if true.

**Check:** `builds info` shows the build as valid and ready for testing.

## Step 4: internal TestFlight

Internal testers are people on the user's App Store Connect team (up to 100). They need no Beta App Review.

```sh
asc --read-only testflight groups list --app APP_ID --output table
```

If there is no internal group yet, **STOP**, then:

```sh
asc testflight groups create --app APP_ID --name "Internal" --internal --access-all-builds
```

Add "What to Test" notes so testers know what changed:

```sh
asc --read-only builds test-notes view --app APP_ID --latest --locale en-US
asc builds test-notes create --app APP_ID --build-number "42" --platform IOS --version "1.2.0" --locale en-US --whats-new "New onboarding and paywall. Please try a purchase with a sandbox account."
```

`test-notes view` answers "no localization found" when the build has no notes yet: create them. If notes already exist, use `asc builds test-notes update --build-id BUILD_ID --locale en-US --whats-new "..."`
instead. You can also pass `--test-notes "..." --locale en-US` to `asc builds upload` in step 3.

**Check:** the user gets the build in the TestFlight app on their phone and runs the core flow.

## Step 5: external TestFlight (optional)

External testers are anyone with an email or a public link, up to 10,000. The **first build of each version** has
to pass Beta App Review, which usually takes about a day.

1. **STOP.** Create the external group (this changes the account):

   ```sh
   asc testflight groups create --app APP_ID --name "Beta Testers" --public-link-enabled --public-link-limit-enabled --public-link-limit 250 --feedback-enabled
   ```

2. **STOP** for each tester. Adding a tester sends them an email invitation, and only the user may decide who
   gets one:

   ```sh
   asc testflight testers add --app APP_ID --email TESTER_EMAIL --group "Beta Testers"
   ```

3. Attach the build to the group. Preview with `--dry-run` first:

   ```sh
   asc builds add-groups --app APP_ID --latest --group "Beta Testers" --dry-run
   ```

4. **STOP.** Submitting for Beta App Review is a submission to Apple. After a clear yes:

   ```sh
   asc builds add-groups --app APP_ID --latest --group "Beta Testers" --submit --confirm
   ```

   Or submit a specific build: `asc testflight review submit --build-id BUILD_ID --confirm`.

5. Watch status read-only: `asc --read-only testflight review view --app APP_ID`.

There is also a one-shot command that uploads, attaches groups and optionally submits:
`asc publish testflight --app APP_ID --ipa app.ipa --group "Beta Testers" --wait`. Adding `--submit --confirm` sends
it to Beta App Review in the same run, so treat that flag like step 4.

## Step 6: prepare the App Store version

Release to the App Store only after TestFlight testing passes.

1. Check what exists: `asc --read-only versions list --app APP_ID`.
2. **STOP**, then create the version if it is missing. `MANUAL` release type means nothing goes live until the
   user presses release:

   ```sh
   asc versions create --app APP_ID --version "1.2.0" --platform IOS --release-type MANUAL
   ```

3. Fill the listing (see the document skill-app-store-listing). That covers description, keywords, what's new,
   screenshots, support URL and privacy URL.
4. App Review details: a contact name, email and phone. If the app has a login, give Apple a **demo account**.
   The user types the demo password into App Store Connect themselves; never put it in a command or a file
   in the repo.
5. If the app sells subscriptions for the first time, they must go into the same submission. `asc review submit`
   below adds only the version, so in that case use the step-by-step submission in the document
   [skill-asc-subscriptions](../../benji-money/references/skill-asc-subscriptions.md) (step 8) instead of step 7's submit command.
6. Optional: `asc release stage --app APP_ID --version "1.2.0" --build-id BUILD_ID --copy-metadata-from "1.1.0" --dry-run`
   prepares a version from the previous one without submitting. Run it with `--confirm` only after the user
   approves.

## Step 7: validate, then submit for App Review

Run the checks first. They read only:

```sh
asc --read-only validate --app APP_ID --version "1.2.0" --platform IOS --output table
asc --read-only review doctor --app APP_ID
asc --read-only status --app APP_ID --output table
```

`validate` exits non-zero when it finds blocking issues ("found 1 blocking issue(s)"): the command worked, and the
table lists what to fix before submitting.

`validate` checks listing limits, screenshots, the attached build, encryption, pricing, age rating, review details
and subscriptions. Fix every error and read every warning to the user.

**STOP.** Submitting for App Review sends the app to Apple. Summarise for the user: version, build number,
release type, and anything `validate` warned about. After a clear yes:

```sh
asc review submit --app APP_ID --version "1.2.0" --build-id BUILD_ID --confirm
```

Then watch it, read-only:

```sh
asc --read-only status --app APP_ID --until review-done --timeout 48h
```

Review usually takes one to two days. If Apple rejects the app, read the message in App Store Connect with the
user, fix the specific point, and resubmit. Never resubmit the same build unchanged hoping for a different
reviewer.

If the user wants to pull a submission back before review starts: `asc submit cancel --version-id VERSION_ID --app APP_ID --confirm`
(ask first).

## Step 8: after approval

With `MANUAL` release, the user chooses when to release. That is a public action, so it is their call. Use
phased release for anything risky. After release, bump the version in Xcode for the next cycle so you never upload
a build to an already-released version.

## Done when

- The build is VALID, tested internally, and (if used) live for external testers.
- `asc validate` passes for the App Store version.
- The user approved the submission, and `asc status` shows it in review or approved.
