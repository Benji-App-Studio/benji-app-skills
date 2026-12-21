---
name: benji-launch
description: Gets an iPhone app onto the App Store - connects App Store Connect from the terminal, writes the listing (name, subtitle, keywords, description, screenshots), checks the app for rejection risks, builds and uploads it, runs TestFlight, submits for review and handles a rejection. Use when the user wants to publish or update an app, set up App Store Connect, write or improve an App Store listing or ASO, make store screenshots, upload a build, or fix an App Review rejection.
---

# Publish it

The benji skill (`../benji`) keeps the plan: save each step with `../benji/scripts/project.py` if the user has a project.

Paths and commands here are relative to this skill's folder. Run scripts by their full path, from the user's app folder.

## What only the user can do

Tell them early, because the first two can take days: join the Apple Developer Program (99 USD a year), accept the Paid Apps agreement and fill in banking and tax, create their App Store Connect key, and answer Apple's privacy and age questions truthfully. [Set up your accounts](references/app-store-set-up-your-accounts-and-test-builds.md) walks through it.

## The steps

1. **Connect** App Store Connect: [skill-asc-setup](references/skill-asc-setup.md). The user makes the key and enters it themselves.
2. **App record and products:** step 2 of [native release](references/native-release.md), then `benji-money`.
3. **Listing** (`s4-store-listing`): [skill-app-store-listing](references/skill-app-store-listing.md) and the copy blocks in [templates-app-store](references/templates-app-store.md). The first three screenshots sell the result, not the menu. `python3 ../benji/scripts/calc.py assets width=… height=…` checks image sizes for Apple's creative slots.
4. **Check the app** (`s4-submit`):

   ```bash
   python3 scripts/ship_check.py <app folder> --online
   ```

   Fix everything marked FIX. Decide everything marked LOOK with the user. Then go through [what gets apps rejected](references/rule-app-review-and-ratings.md).
5. **Build, upload, test, submit:**
   - SwiftUI or Xcode project, including every starter app: [native release](references/native-release.md)
   - Expo project: [skill-eas-build-submit](references/skill-eas-build-submit.md)
6. **After approval:** release by hand, ask for ratings the honest way, and book the first weekly review in `benji-numbers`.

## Stop for a yes

Before each of: creating the app record, creating products, uploading a build, inviting testers, submitting for review, releasing. Say what will happen and what can't be undone.

## If it's rejected

Rejections are normal. Read the message with the user, find the exact guideline, fix that point and nothing else, answer the reviewer politely in App Store Connect, and resubmit. If the reviewer misunderstood, explain with a screenshot or a short recording. Never resubmit the same build hoping for someone else.

Everything else is in the [index](references/INDEX.md). Next: `benji-grow`.
