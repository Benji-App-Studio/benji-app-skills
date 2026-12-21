# Release a native app: from folder to App Review

For SwiftUI and Xcode projects, including every starter app. It uses the `asc` tool, so do [skill-asc-setup](skill-asc-setup.md) first. The longer background for each command is in [skill-asc-release](skill-asc-release.md); where the two differ, this page is right for the starter apps.

The build commands were checked against `asc` 6.3.0 and Xcode 27. `asc` changes often: if yours is newer, run a command with `--help` before the first use and follow the help.

**STOP** means explain what will happen and wait for a clear yes.

In the commands, `App` is the project's name, such as `DailyDots`, and `APP_ID` is the number App Store Connect gives the app. Find the scheme with `xcodebuild -list -project App.xcodeproj` and pick the one named after the app, not the RevenueCat ones.

## 1. Check the app

```sh
python3 <benji-launch>/scripts/ship_check.py . --online
```

Go on only when nothing is marked FIX.

## 2. The app record

Needed once, before products can be created. **STOP:** the bundle id and SKU are permanent, and the name must be free in the App Store.

- **On the website (simplest):** App Store Connect › Apps › + › New App. Choose iOS, the name, the main language, the bundle id and any SKU. If the bundle id isn't in the list, register it first: `asc bundle-ids create --identifier "com.yourname.yourapp" --name "Your App"`.
- **From the terminal:** `asc web apps create --name "Your App" --bundle-id "com.yourname.yourapp" --sku "yourapp1"`. This signs in with the user's Apple ID, so **the user runs it** in their own terminal and types the password and code there.

Then `asc --read-only apps list --output table` shows the APP_ID.

An app that uses Apple Health, or has a widget, needs that on its App ID too. Xcode adds it when the project is opened once with the user's team selected under Signing & Capabilities. Do that before the first terminal build.

## 3. Version and build number

On a starter app edit `Config/App.xcconfig`:

```
APP_VERSION = 1.0.0
APP_BUILD = 1
```

Raise `APP_BUILD` for every upload, and `APP_VERSION` for every release. Ask Apple for the next free number: `asc --read-only builds next-build-number --app APP_ID --version 1.0.0 --platform IOS`.

**Don't use `asc xcode version edit` or `bump` on a starter app.** They overwrite the project's link to `App.xcconfig` with fixed numbers, and later edits to that file stop working. On other projects they're fine.

`APP_TEAM_ID` must be set in the same file, or signing fails.

## 4. Archive and export

Both happen on the Mac and send nothing to App Review.

```sh
asc xcode archive --project App.xcodeproj --scheme App --configuration Release --clean \
  --archive-path .asc/artifacts/App.xcarchive --xcodebuild-flag=-allowProvisioningUpdates
asc xcode export --archive-path .asc/artifacts/App.xcarchive --ipa-path .asc/artifacts/App.ipa \
  --xcodebuild-flag=-allowProvisioningUpdates
```

`-allowProvisioningUpdates` lets Xcode create the signing files in the user's Apple account, so mention it before the first run. Add `.asc/` to `.gitignore`.

| It says | It means |
|---|---|
| Signing requires a development team | `APP_TEAM_ID` is empty or wrong |
| No profiles for … were found | Open the project in Xcode once with the team selected, or add `-allowProvisioningUpdates` |
| No account for team | The user signs in under Xcode › Settings › Accounts |
| The scheme isn't found | Check `xcodebuild -list`; open the project in Xcode once |

No luck in the terminal? In Xcode: choose **Any iOS Device**, then Product › Archive › Distribute App › App Store Connect. The result is the same.

## 5. Upload

**STOP.** Say which version and build number goes to Apple.

```sh
asc builds upload --app APP_ID --ipa .asc/artifacts/App.ipa --wait
```

Processing usually takes 5 to 30 minutes. Apple emails the account if something is wrong with the file. "Missing API declaration" means the privacy manifest doesn't cover something the app uses: `ship_check.py` says what. The starter apps already declare that they use no special encryption, so there's no compliance question.

## 6. TestFlight

Install it from TestFlight on a real phone and walk through [the quality bar](../../benji-build/references/quality-bar.md) once more, with a sandbox purchase, a cancel and a restore. Set-up commands: steps 4 and 5 of [skill-asc-release](skill-asc-release.md). Inviting people sends them email, so **STOP** first.

Don't skip this. The build you submit is the one you tested.

## 7. Fill in the version

- Listing text, screenshots, support and privacy links: [skill-app-store-listing](skill-app-store-listing.md).
- **App Privacy:** on the website under App Privacy. An unchanged starter app keeps everything on the phone. RevenueCat still processes purchase history, so follow [RevenueCat's own guide](https://www.revenuecat.com/docs/platform-resources/apple-platform-resources/apple-app-privacy) for the answers. Any analytics or ads service adds more. The user answers and publishes this themselves.
- **Age rating, category, copyright, content rights:** on the website.
- **Review notes:** what the app does in two sentences, where the paywall is, and that a sandbox account works. If Health, location or the camera is used, say where. If there's a login, the user types a demo account in themselves.
- **Release type:** manual, so nothing goes live before the user says so.

## 8. Submit

```sh
asc --read-only validate --app APP_ID --version "1.0.0" --platform IOS --deep --output table
asc --read-only validate subscriptions --app APP_ID --output table
```

It exits with an error while something still blocks; the table says what.

**STOP.** Read back the version, the build number, the products and any warning.

- **First version with subscriptions:** they must go in the *same* submission as the app. Easiest on the website: open the version, add the subscriptions under In-App Purchases and Subscriptions, choose the build, Add for Review, Submit. The terminal way is step 8 of `skill-asc-subscriptions.md` in `benji-money`.
- **Later versions:** `asc review submit --app APP_ID --version "1.1.0" --build-id BUILD_ID --confirm`.

Most reviews take a day or two. `asc --read-only status --app APP_ID --output table` shows where it is.

## 9. After approval

**STOP**, then release it from the website. Then:

- [ ] Download the live app on a phone and buy the cheapest plan for real. Refund it through Apple if the user wants the money back.
- [ ] Revenue shows up in RevenueCat, and events in the analytics tool
- [ ] Raise `APP_VERSION` for the next round
- [ ] Commit, and tag the commit with the version
