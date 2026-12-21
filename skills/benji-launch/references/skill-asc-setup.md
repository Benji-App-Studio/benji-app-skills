# Set up the asc CLI with your own App Store Connect API key

This is a procedure for the user's coding agent. Follow it step by step on the user's own Mac. `asc` is a
command-line client for the App Store Connect API. Once it is connected you can read and manage apps, builds,
TestFlight, subscriptions and listings from the terminal (see the documents [skill-asc-release](skill-asc-release.md),
[skill-asc-subscriptions](../../benji-money/references/skill-asc-subscriptions.md) and skill-app-store-listing).

Commands were checked against `asc` 6.3.0 (`asc --version`). If the user has a newer version, run the same
command with `--help` first and follow the help text where it differs.

## Rules for the agent (read before step 1)

- **Never ask the user to paste a key, a private key file's contents, a token or a password into the chat.**
  The user types secrets only into Apple's website, a password prompt, or a file they create themselves.
- **Never print a secret.** Do not `cat`, `head`, `open` or otherwise read the `.p8` file. Do not read
  `~/.asc/config.json` or `./.asc/config.json`. Do not run `asc auth token` or any command that prints a bearer
  token or JWT. Do not run `asc auth export-to-config` (it copies credentials from the keychain into a file).
- Refer to the key only by its **file path** (for example `~/.appstoreconnect/private_keys/AuthKey_KEYID.p8`) or
  by an **environment variable name**. The Key ID and Issuer ID are identifiers, not secrets, but still let the
  user type them into the command rather than echoing them back.
- Use `--read-only` (or `ASC_READ_ONLY=1`) on every verification command in this skill. With that flag, asc
  refuses any request that would change something before it is sent.
- Stop and ask the user before anything that changes an account, costs money, submits something for review,
  or needs a secret. This skill marks those points with **STOP**.

## Prerequisites

- A Mac with Homebrew, and an Apple Developer Program membership (paid, active).
- The user can sign in to App Store Connect with a role that can create API keys. Team keys are created by
  the **Account Holder**, or by an Admin if the Account Holder has allowed it.
- An app record already exists in App Store Connect, or the user plans to create one. The connection test
  below works even with zero apps.

## Step 1: install asc

Check first; install only if it is missing.

```sh
command -v asc && asc --version
```

If nothing prints, install it with Homebrew (the formula is in Homebrew's core tap; project page https://asccli.sh):

```sh
brew install asc
```

After installing, run `asc --version` again and note the version for the user.

**Check:** `asc --version` prints a version. `asc --help` lists subcommands such as `auth`, `apps`, `builds`,
`testflight`, `subscriptions`, `screenshots`, `validate`.

## Step 2: the user creates an API key in the browser

**STOP.** Creating an API key changes the user's Apple account. Ask the user to do this themselves, and
explain what to do:

1. Open https://appstoreconnect.apple.com/access/integrations/api (Users and Access, then Integrations, then App
   Store Connect API).
2. If asked, request access to the API (the Account Holder does this once).
3. Under **Team Keys**, click the add button, give the key a name such as "asc on my Mac", and choose a role.
   **App Manager** is enough for builds, TestFlight, listings and subscriptions. Choose Admin only if the user
   knows they need it. Smaller roles mean less damage if the file ever leaks.
4. Download the `.p8` file. **Apple allows the download only once.** If it is lost, revoke the key and make a new
   one.
5. Note the **Key ID** (shown in the key row) and the **Issuer ID** (shown above the key list).

Tell the user where to store the file. A good default is a folder outside every project:

```sh
mkdir -p ~/.appstoreconnect/private_keys
chmod 700 ~/.appstoreconnect/private_keys
```

The user moves the downloaded `AuthKey_KEYID.p8` into that folder themselves (Finder or `mv`). Then restrict
it:

```sh
chmod 600 ~/.appstoreconnect/private_keys/AuthKey_*.p8
ls -l ~/.appstoreconnect/private_keys/
```

**Check:** `ls -l` shows the file with `-rw-------` permissions. Only the listing is shown, never the content.

**Never** put the `.p8` inside the app's repository. If the user insists on a project folder, add the path to
`.gitignore` first and confirm with `git check-ignore -v PATH_TO_KEY` before anything else.

## Step 3: connect asc to the key

**STOP.** This step registers credentials on the user's machine. Let the user run it in their own terminal
so the IDs never pass through the chat. Give them this template and let them fill in the two IDs and the path:

```sh
asc auth login \
  --name "main" \
  --key-id "KEY_ID" \
  --issuer-id "ISSUER_ID" \
  --private-key ~/.appstoreconnect/private_keys/AuthKey_KEY_ID.p8 \
  --network
```

What the flags do (from `asc auth login --help`):

- Credentials go into the **macOS keychain** when it is available. Once stored there, asc keeps working even if
  the `.p8` file is later moved.
- `--network` makes one light API call to prove the key works.
- `--fix-permissions` sets the key file to `0600` if it is too open. asc refuses to read a key file that other
  users can read.
- `--key-type individual` is for an Individual key (created under your own user, not Team Keys). Individual keys
  need no Issuer ID.
- Avoid `--bypass-keychain` and `--local`. They write credentials into a `config.json` on disk, and `--local`
  puts it inside the current repository (`./.asc/config.json`). If the user must use them, add `.asc/` to
  `.gitignore` first.

The first login is saved as a profile. With several keys (for example two developer accounts), each one gets a
`--name`, and `asc auth switch --name NAME` or `asc --profile NAME ...` picks one.

**Check:** the command ends without an error. If it fails, read the message: the usual causes are a wrong Key ID,
a wrong Issuer ID, a key that was revoked, or file permissions. Do not ask to see the key to debug it.

## Step 4: verify, read-only

Run these yourself. They only read.

```sh
asc --read-only auth status --validate
asc --read-only auth doctor
asc --read-only apps list --output table
```

- `auth status --validate` shows which profile is active and confirms it with a network check.
- `auth doctor` looks for configuration problems (for example a config file that is too readable, or conflicting
  environment variables). Run `asc auth doctor --fix --confirm` only after the user agrees, because it changes
  files.
- `apps list` should show the user's apps with their numeric **App ID** (the Apple ID of the app). Save the
  App ID in the project's notes file; the other asc skills use it as `APP_ID`.

If `apps list` is empty, check that the app record exists in App Store Connect and that the key's role can see
it.

**Check:** all three commands succeed and the expected app appears.

## Step 5: make reads safe by default (optional)

For day-to-day exploration, the user can add `export ASC_READ_ONLY=1` to their shell profile. Write commands in
the other skills then need an explicit override, which is a useful speed bump. If they do this, remember to tell
them when a later skill needs writes.

## Troubleshooting without touching secrets

- "A required agreement is missing or has expired": Apple blocks API access for the whole team until the Account
  Holder accepts the latest agreement at https://appstoreconnect.apple.com/agreements. Nothing in asc can fix it;
  ask the user to accept it (only the Account Holder can), then run `asc --read-only apps list` again.
- "unknown command": run `asc --help` and `asc SUBCOMMAND --help`; names can change between versions.
- Credential source confusion: `--profile` or `ASC_PROFILE` selects a stored profile. With no profile selected, a
  complete set of asc credential environment variables skips the stored lookup entirely; otherwise asc uses the
  stored default profile, and environment variables only fill missing fields. `--strict-auth` rejects mixed
  sources. `asc auth status --verbose` shows which source won, without printing the key.
- Config lookup order: `ASC_CONFIG_PATH`, then the nearest `.asc/config.json` walking up from the current folder,
  then `~/.asc/config.json`. A stray `.asc` folder in a parent directory can override the keychain profile.
- To remove the credentials from this Mac: `asc auth logout` (ask first). To kill the key everywhere, the user
  revokes it on the same App Store Connect page.

## Done when

- `asc --version` is recorded in the project notes.
- The `.p8` lives outside the repo with `0600` permissions, and nothing in git references its contents.
- `asc --read-only auth status --validate` passes and `asc --read-only apps list` shows the app and its App ID.
