# Reference index

Open only the files the current step needs. Each line says what the file is for.

## Start with these

- [Connect a starter app's purchases](template-purchases.md): The starter apps have the paywall, plan picker, purchase, restore and entitlement code already.

## Decision rules

- [Hard paywall first, no free trial until people pay without one](rule-hard-paywall-no-trial.md): Apply when choosing your paywall model and trial at launch. Show value in onboarding, then a hard paywall; launch with no free trial unless your category clearly expects one, and judge trials later on revenue per install at day 30 to 90.
- [Plans and starting prices - 2 or 3 plans, billed price first](rule-plans-and-starting-prices.md): Apply when setting up plans and prices for launch. Start at $4.99 a week and $29.99 a year with no data, keep 2 or 3 plans anchored on the annual, pre-select it, show the billed amount most clearly, price per country, no lifetime deals.
- [Paywall screen rules - placement, contents and trust](rule-paywall-screen.md): Apply when designing or reviewing a paywall screen. Place it right after the first result, restate the user's goal, show 2-3 plans with the billed amount clearest, a visible close button from the first second, honest Cancel anytime, Restore and legal links.
- [One honest exit offer, 25-33% off](rule-exit-offers.md): Apply when adding a second offer for people who close the paywall or cancel payment. One offer per moment, never back to back, 25-33% off for one-time offers, 50%+ only for real events, trial swap only when trial-to-paid is below 20%.
- [Paywall tests - fix the broken number, judge on revenue per install](rule-paywall-tests.md): Apply before and while running paywall or price tests. Fix the weakest of the 3 numbers first, match test volume to revenue stage, change one thing at a time, and call winners on revenue per install or ARPU at day 30 or 90, not on conversion.

## Tool guides

- [Create auto-renewable subscriptions with asc](skill-asc-subscriptions.md): Agent procedure to set up a subscription group, products, prices, localizations, an intro offer and the review screenshot in App Store Connect with the asc CLI, then validate and submit them with the app version.
- [Set up a Superwall paywall, campaign and placements](skill-superwall-paywall.md): Agent procedure to connect an iOS app to Superwall, match its products to App Store Connect, design a paywall, wire campaigns and placements in the SDK, gate features through one subscription state, and test in sandbox before anything goes live.
- [Set up RevenueCat for an iOS app](skill-revenuecat-setup.md): Agent procedure to create a RevenueCat project and App Store app, connect it to App Store Connect, model products, an entitlement and a current offering, configure the SDK, and prove a sandbox purchase unlocks access.

## Fill-in templates

- [Templates: Onboarding, paywalls, pricing and retention](templates-paywalls.md): Templates, checklists and prompts for “Onboarding, paywalls, pricing and retention”: every copy-paste block from the guide, ready to fill in.

## Guides

- [Onboarding, paywalls, pricing and retention: The short version](paywalls-overview.md): Guide summary of “Onboarding, paywalls, pricing and retention”: Build an onboarding flow and paywall that turn installs into subscribers, set prices you can defend, test them in the right order, and keep the people who pay.
- [Onboarding, paywalls, pricing and retention: Know your 3 numbers first](paywalls-know-your-3-numbers-first.md): Know your 3 numbers first. A subscription app earns through a chain.
- [Onboarding, paywalls, pricing and retention: Choose your model: hard or soft paywall, trial or not](paywalls-choose-your-model-hard-or-soft-paywall-trial-or-not.md): Choose your model: hard or soft paywall, trial or not. Covers: The case for a hard paywall; The case for a softer wall; How to choose; Free trial or no trial.
- [Onboarding, paywalls, pricing and retention: Set prices you can defend](paywalls-set-prices-you-can-defend.md): Set prices you can defend. Covers: Plans; Starting prices; Anchor honestly; How high?; Check the price against what a customer costs; Per country, and no lifetime deals; Web checkout.
- [Onboarding, paywalls, pricing and retention: Design an onboarding that sells](paywalls-design-an-onboarding-that-sells.md): Design an onboarding that sells. Covers: What onboarding is for; Match the length to the pain; What to ask, and why; Show the product working before the price; Persuade without misleading; A high-pain flow, screen by screen; Permissions, email…
- [Onboarding, paywalls, pricing and retention: Build the paywall screen](paywalls-build-the-paywall-screen.md): Build the paywall screen. Covers: Where it goes; What goes on it; Start from an archetype; Details that tested well (self-reported).
- [Onboarding, paywalls, pricing and retention: Exit offers, discounts and trial plays](paywalls-exit-offers-discounts-and-trial-plays.md): Exit offers, discounts and trial plays. One honest second offer can win back some of the people who close the paywall.
- [Onboarding, paywalls, pricing and retention: Stay inside Apple's rules](paywalls-stay-inside-apple-s-rules.md): Stay inside Apple's rules. @frederickjames sorted common tactics against Apple's App Review Guidelines.
- [Onboarding, paywalls, pricing and retention: Set up Superwall in your app](paywalls-set-up-superwall-in-your-app.md): Set up Superwall in your app. Covers: Build your paywall with the Superwall editor and your AI agent.
- [Onboarding, paywalls, pricing and retention: Test in the right order](paywalls-test-in-the-right-order.md): Test in the right order. Covers: Measure first; What to test first; Set up a price test in Superwall; How to read a result.
- [Onboarding, paywalls, pricing and retention: Keep subscribers: retention and win-back](paywalls-keep-subscribers-retention-and-win-back.md): Keep subscribers: retention and win-back. Covers: Win the first 24 hours; Loops, streaks and widgets; Competition and friends; Give people something to lose; Notifications, support and renewal reminders; Cancellations and refunds; Win-back.
- [Onboarding, paywalls, pricing and retention: Benchmarks and numbers](paywalls-benchmarks-and-numbers.md): Benchmarks table for “Onboarding, paywalls, pricing and retention”: every number the guide quotes, with its source and context. Use it to sanity-check your own numbers.
- [Onboarding, paywalls, pricing and retention: Mistakes to avoid; Do this week](paywalls-mistakes-and-this-week.md): Common mistakes and the "do this week" action list for “Onboarding, paywalls, pricing and retention”. Use it as a checklist before and after working through the guide.
