---
name: benji-money
description: Sets an app's prices, plans, free trial and paywall, then creates the App Store subscriptions and connects RevenueCat or Superwall, including the RevenueCat setup for Benji's starter apps. Use when the user asks what to charge, hard or soft paywall, trial or no trial, wants a better paywall or onboarding conversion, or needs subscriptions, in-app purchases, RevenueCat or Superwall set up or fixed.
---

# Charge for it

The benji skill (`../benji`) has the calculators and keeps the plan. Save each step with `../benji/scripts/project.py` if the user has a project.

Paths and commands here are relative to this skill's folder. Run scripts by their full path, from the user's app folder.

## Decide first

1. **Does it work on paper?** `python3 ../benji/scripts/calc.py money price=… cpi=… installsThatPayPercent=…` with the user's numbers, or named defaults before launch.
2. **Plans and prices** (`s4-price`): start from [plans and starting prices](references/rule-plans-and-starting-prices.md). Two or three plans, weekly and yearly, yearly preselected. Compare with what the competitors found in `benji-idea` charge. `calc.py price` writes honest price lines.
3. **Hard or soft, trial or not:** [the rule](references/rule-hard-paywall-no-trial.md). Show the value before the price either way.
4. **The screen** (`s4-paywall`): [paywall screen rule](references/rule-paywall-screen.md), then the copy blocks in [templates-paywalls](references/templates-paywalls.md).

Starter apps ship with a working paywall and sample prices. Whether it is hard or soft, and its plans, are choices already made in that app: keep them unless the rules above give a reason to change.

## Then set it up

| Task | Guide |
|---|---|
| Create the subscriptions in App Store Connect | [skill-asc-subscriptions](references/skill-asc-subscriptions.md), after `skill-asc-setup.md` in `benji-launch` |
| Connect a starter app to RevenueCat | [template-purchases](references/template-purchases.md), which has the exact ids that app expects |
| Connect any other app to RevenueCat | [skill-revenuecat-setup](references/skill-revenuecat-setup.md) |
| Design and test paywalls without app updates | [skill-superwall-paywall](references/skill-superwall-paywall.md) |

Start with RevenueCat and the paywall in the app. Add Superwall when there's enough traffic to test paywalls.

Before creating anything: the **Paid Apps agreement** must be active in App Store Connect (only the account holder can accept it), and **product ids are permanent**. Show the user the full list of products, ids and prices and get a yes.

## Later: improve it

- One test at a time, in [this order](references/rule-paywall-tests.md), judged on revenue per install, not on trial starts.
- One [exit offer](references/rule-exit-offers.md), once the main paywall works.
- Keeping subscribers: [retention and win-back](references/paywalls-keep-subscribers-retention-and-win-back.md).

## Never

- A countdown that resets, a fake discount, an invented review, or a trial whose end is hidden. [Apple's rules](references/paywalls-stay-inside-apple-s-rules.md) list what gets rejected.
- A secret key in the app or the chat. The app uses only the public key that starts with `appl_`.

Everything else is in the [index](references/INDEX.md). Next: `benji-launch`.
