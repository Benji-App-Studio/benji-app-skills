# Build your app fast with AI: Wire in subscriptions, analytics and crash reports

## Wire in subscriptions, analytics and crash reports
Do this in week one, because Apple's paperwork has waiting built in. [@xburak](https://x.com/xburak/status/2103904231581159507)'s list of first-app pain includes tax and banking forms before your first dollar, products that won't load in testing, and finding out your first in-app purchase has to go to review together with an app version.

### Subscriptions: the build side
1. In App Store Connect, accept the Paid Applications Agreement and add tax and banking details.
   *App Store Connect › Business › Agreements: click View and Agree to Terms on the Paid Apps Agreement, then add tax and banking. Screenshot: Fuego's help centre*
2. Create a subscription group and its products, and copy the product IDs exactly. Prices are [the paywalls guide](../../benji-money/references/paywalls-overview.md).
   *Your app › Subscriptions: click Create to make the subscription group. Screenshot: Adapty's documentation*
3. Connect your subscription service. Expect it to ask for a `.p8` key file, which App Store Connect generates so the service can act for your app.
   *Users and Access › Integrations › In-App Purchase: click + to generate the key, download the .p8 file (only possible once) and note the Issuer ID. Screenshot: RevenueCat's documentation*
4. Define one entitlement, the flag for what a user paid for (say `pro`), and check it in one place in the code.
5. Show store prices on the paywall, never hard-coded ones, and add a working Restore Purchases button. App Review expects one.
6. Test in the sandbox, Apple's fake-money mode: buy, cancel, renew and restore on a real phone with a sandbox account.
   *Users and Access › Sandbox › Test Accounts: click + to add a sandbox tester. Screenshot: Adapty's documentation*
   *On the iPhone: Settings › Developer › Sandbox Apple Account › Sign In with the tester you created. Screenshot: Adapty's documentation*
7. If your server unlocks anything, check the entitlement there too. Services send webhooks, messages to your server when something happens, like a cancellation. Verify each signature before acting.

Products won't load? Check that the agreement, tax and banking are active; the product IDs match exactly; the bundle ID (your app's unique ID, like `com.you.app`) matches; the product details are complete; and the phone is signed into a sandbox account.

### Analytics: the events that decide your app's fate
Events are records of things users do. @jakecastilloooo watches 3 numbers, with targets: 5 installs per 1,000 views, 75% of installs reaching the paywall, and 10% or more of those paying. A weak first number points at your content, a weak second at onboarding, a weak third at the offer. [@carlmonkft](https://x.com/carlmonkft/status/2103429573098492004) adds download-to-paid and trial start rate. @chhddavid adds onboarding drop-off, reaching the core action, and coming back the next day and a week later. You only see any of this if the events exist from day one.

**Event plan (docs/events.md)**
```text
EVENT            FIRES WHEN                              PROPERTIES
first_open       first launch                            app_version, device_model, os_version, country, source
onboarding_step  each onboarding screen                  step_number, step_name
onboarding_done  onboarding finished                     seconds_taken
first_win        first result shown                      seconds_since_install
paywall_view     paywall shown                           placement
trial_start      trial begins (from subscription tool)   product_id
purchase         first charge (from subscription tool)   product_id, price, currency
core_action      loop action completed                   count_today
share            result shared or screenshotted          screen
push_permission  notification prompt answered            granted
error_shown      error displayed                         screen, error_code
```

- Define events once, in `docs/events.md`, and have the agent update it with every change.
- Take money events from your subscription service, which sees renewals and refunds the app can't.
- Attach device model and app version to everything. Comparing cohorts, groups that share a trait, is where the surprises hide.
- Verify before you trust: fresh install, walk every step, watch each event arrive once.

> **Example:** @rossark0 announced 80%+ conversion on a hard paywall (one you must pass to use the app), then corrected it in the replies, blaming a wrongly set flag and a webhook sync issue. The real rate was about 6.5%, inside the 3–8% range he cites as normal for hard paywalls.

> **Example:** [@Jibran_05](https://x.com/Jibran_05/status/2079269941857919222)'s team behind 2025 Wrapped, which he says hit #1 overall on the App Store, split onboarding completion by phone model. Newer iPhones finished far more often, because the photo processing overwhelmed older ones. New loading screens, caching and small touches, like showing friends' names during the wait, raised completion sharply, he reports.

**Ad attribution** (strategy in [the ads guide](../../benji-grow/references/ads-overview.md)) means crediting each install or purchase to the ad behind it. Add Meta's SDK first with your key conversion events, run an MMP (mobile measurement partner, a service that does this crediting across ad networks) alongside it, and move campaigns to the MMP once it has data. Tracking people across other companies' apps needs Apple's App Tracking Transparency (ATT) prompt first. Without it, you break Apple's rules.

You can also connect your ad and analytics accounts to an agent through their APIs and ask for a daily summary. Useful, but you make the call.

### Crash reporting basics
Xcode Organizer shows crash reports from TestFlight and App Store users who share diagnostics. Add Sentry or Firebase Crashlytics before your first TestFlight build, and trigger one test crash to confirm it arrives tagged with the app version. Keep secrets and personal data out of logs, and fix the top crash before each release.
