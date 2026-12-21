# Make a starter app your own

`start_app.py` handles identity. This is the rest. Do it in this order: the first three decide whether the app earns, and Apple rejects apps that are near-copies of others.

## 1. Settings file

`Config/App.xcconfig` is the only setup file: name, bundle id, version, build number, team id, support email, Terms and Privacy links, accent colours for light and dark. Links go in without `https://` (Xcode reads `//` as a comment). The bundle id is permanent once an app record exists.

The project and scheme keep the starter app's name, for example `DailyDots.xcodeproj`. Nobody sees that. Leave it: renaming targets breaks more than it fixes.

## 2. The angle

Write one sentence: who it is for that the original wasn't, and what it does for them. Change the app to match it.

- **Onboarding** (`Sources/Config/OnboardingConfig.swift`): the questions, options and closing message. Ask only what changes something later.
- **Paywall** (`Sources/Config/PaywallConfig.swift`): headline, benefits, plans. Benefits must be things the app does today.
- **Core feature** (`Sources/Features/`): the content, presets and defaults for this audience. A habit tracker for new nurses starts with a nurse's habits.
- **Made-up reviews and figures.** Some starter apps show sample quotes, names and numbers so the screens look finished. They aren't real. Use genuine ones with permission, or remove that screen. `ship_check.py` won't pass while they're there.
- **Hidden assumptions.** When does a new day start? What counts as a streak, a week, a meal? Someone who works nights or fasts for religion will trip over the default.
- **Text with the old name in it.** `ship_check.py` lists every line.

## 3. The look

- **Icon:** a new 1024 × 1024 PNG with no transparency, replacing the one in `Sources/Resources/Assets.xcassets/AppIcon.appiconset`. One simple shape that reads at the size of a fingernail.
- **Art and characters:** replace the mascot and illustrations. They're in every other copy of this starter app. Keep file names and sizes and the code needs no changes. The user must have the right to use whatever replaces them.
- **Colours and type:** `Sources/Theme/` is the only place they're defined. Set light and dark. Check text contrast in both.

## 4. Permissions

Open `Sources/Resources/Info.plist` and read each permission message as if you were the user. It must say what this app does with the camera, location or Health data, and be true. If a feature that needs a permission is removed, remove the permission and its capability too: asking for access the app doesn't use is a rejection.

If the project is ever regenerated with `xcodegen generate`, make the same change in `project.yml`, because the Info.plist is written from it.

## 5. What the starter apps leave out on purpose

- **Real purchases.** With no key, buying is practice and gives Pro away. Never submit like that. See `template-purchases.md` in `benji-money`.
- **Analytics.** Add one tool (Mixpanel guide in `benji-numbers`), then update the privacy manifest, the App Privacy answers and the privacy policy to match.
- **Terms and Privacy pages.** The links have to open a real page before review.
- **The privacy manifest.** `start_app.py` adds one that covers saved settings. An app copied by hand needs it too: `assets/PrivacyInfo.xcprivacy` in this skill, added to the app target. Collecting any data, or adding a service that does, means declaring it there.
- **Health and medical wording.** Apps for sleep, fasting, food, periods, migraines, pregnancy, exercise or mental health must not diagnose, promise results or replace a doctor. Say so in the app, and give a source for any health claim.

## 6. Licence

The starter app's licence comes along as `LICENSE-starter-app.md`. In short: members may build, publish and sell apps made from it and keep what they earn, and may not share or resell the code or a template made from it. Keep the app's own repository private.

## Check

```bash
scripts/check.sh
python3 <benji-launch>/scripts/ship_check.py .
```

Then run it once in Xcode from a fresh install: onboarding, paywall, practice purchase, core action, settings, delete the app and do it again.
