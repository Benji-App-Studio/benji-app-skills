# Connect a starter app's purchases

The starter apps have the paywall, plan picker, purchase, restore and entitlement code already. They need products in App Store Connect, the same products in RevenueCat, and one public key.

Until that key is set, buying is practice: it succeeds without charging, so the whole app can be clicked through. **A release build without the key gives everyone Pro for free.** `ship_check.py` stops that.

## What this app expects

`templates.md` in `benji-build` lists each app's packages. The same list with trials and sample prices is in `benji-build/data/templates.json`, and the source is `Sources/Config/PaywallConfig.swift` in the user's app, which wins if they changed plans.

- **Entitlement:** `pro`. Exactly that, not `premium`.
- **Offering:** the current (default) one.
- **Packages:** `$rc_weekly`, `$rc_monthly`, `$rc_three_month`, `$rc_six_month`, `$rc_annual` and `$rc_lifetime` are RevenueCat's standard slots. Names without `$rc_`, such as `offer_annual`, are custom packages in the same offering.

To drop a plan, remove it from `PaywallConfig.swift` as well. A plan in the app without a package behind it doesn't show.

## 1. Plan the products

Write this table and get a yes before creating anything. Product ids are permanent.

| Package | Product id | Kind | Price | Trial or intro offer |
|---|---|---|---|---|
| `$rc_weekly` | `pro_weekly` | subscription, 1 week | | |
| `$rc_annual` | `pro_yearly` | subscription, 1 year | | 7 days free |
| `$rc_lifetime` | `pro_lifetime` | one-time purchase (non-consumable) | | not possible |
| `offer_annual` | `pro_yearly_offer` | subscription, 1 year, lower price | | |

- All subscriptions go in one subscription group, so nobody can hold two.
- The trial is set in App Store Connect as an introductory offer. The app shows whatever the store reports, so the number in the code doesn't matter once the key is in.
- Prices in the code are samples. Use [the pricing rule](rule-plans-and-starting-prices.md).
- Two packages that differ only in the trial (such as `$rc_annual` and `annual_no_trial`) need two products.

## 2. Create them in App Store Connect

Follow [skill-asc-subscriptions](skill-asc-subscriptions.md) with these ids. A lifetime plan is an in-app purchase: create it in App Store Connect under In-App Purchases, type Non-Consumable, or see `asc iap --help`. Each product needs a name, a description, a price and a review screenshot of the paywall.

## 3. RevenueCat

Follow [skill-revenuecat-setup](skill-revenuecat-setup.md) steps 1 to 4, with these changes:

- the entitlement's lookup key is `pro`, and **every** product is attached to it, the lifetime one too
- create one package per row of the table, with the exact package id
- skip its steps 5 and 6: the app already has the SDK and the entitlement check

```sh
rc entitlements create --lookup-key pro --display-name "Pro"
rc packages create OFFERING_ID --lookup-key '$rc_annual' --display-name "Yearly"
rc offerings verify OFFERING_ID --json
```

Keep the single quotes: without them the shell swallows `$rc_annual`.

## 4. The key

`rc apps keys RC_APP_ID`, or RevenueCat's website under API keys, shows the public iOS key. It starts with `appl_`.

```sh
cp Config/Secrets.example.xcconfig Config/Secrets.xcconfig
```

Put the key in `Config/Secrets.xcconfig` as `REVENUECAT_API_KEY = appl_…`. The file is ignored by git. A key that starts with `sk_` is a secret key and must never be in an app; one that starts with `test_` only works in RevenueCat's test store.

## 5. Test on a phone

With a development or TestFlight build and a sandbox tester (App Store Connect, Users and Access, Sandbox):

- [ ] Every plan shows with the store's real price, and the trial wording matches the store
- [ ] Buy: Pro opens, and the customer appears in RevenueCat with sandbox data on
- [ ] Cancel the purchase sheet: nothing changes, no error
- [ ] Delete the app, reinstall, Restore: Pro comes back
- [ ] Let the sandbox subscription run out: Pro goes away

**No plans or no prices?** In this order: Paid Apps agreement not active; product id spelled differently somewhere; product missing its price or name; package without a product (`rc offerings verify`); offering not current; bundle id different between the app, App Store Connect and RevenueCat. New products can take a few hours to appear.
