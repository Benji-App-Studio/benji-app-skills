# Set up RevenueCat for an iOS app

This is a procedure for the user's coding agent. RevenueCat validates purchases, tracks subscription state
across devices and platforms, and gives revenue charts. It sits on top of the App Store products from the document
[skill-asc-subscriptions](skill-asc-subscriptions.md). If the user uses Superwall for paywalls as well, see the note at the end.

Commands were checked against the RevenueCat CLI `rc` 0.1.3 (`rc version`) and the purchases-ios SDK reference.
Every rc command has `--help`, and `rc schema COMMAND` prints its flags; use them if the installed version differs.

## Rules for the agent

- **Sign-in is the user's.** Use browser login: the user runs `rc auth login --oauth`. Do **not** use the
  API-key login, never pass `--api-key`, and never ask for a RevenueCat secret key (they start with `sk_`). If the
  user uses `RC_API_KEY` for automation, they set it in their own shell; never echo it.
- Do not read `~/.config/revenuecat/*.json`; it holds the stored credentials.
- **Apple keys:** do not pass `--app-store-connect-api-key` (a PEM private key) or a shared secret on the command
  line; they end up in shell history. Use `rc setup apple`, which the user runs: it signs in to Apple in their
  terminal, creates the keys, and uploads them straight to RevenueCat without saving or printing them. Or the
  user uploads a key in the RevenueCat dashboard.
- The SDK's **public** key (starts with `appl_` for Apple apps) is meant to ship in the app. It may go in code or
  config. `rc apps keys` lists public keys only.
- **STOP** before each create, attach, set-current or delete. rc asks for confirmation on risky actions; never add
  `--yes` to skip that unless the user approved the specific command.
- Read-only commands you can run freely: `rc auth status`, `rc projects list`, `rc apps list`, `rc products list`,
  `rc entitlements list`, `rc offerings list`, `rc offerings verify`, `rc offerings preview`.

## The model in one minute

- **Product**: the store's product ID (`premium_monthly`), imported or created in RevenueCat per app.
- **Entitlement**: the access level a product unlocks, such as `premium`. The app checks entitlements, never
  product IDs.
- **Offering**: the set of packages a paywall shows. One offering is **current**; the SDK fetches it.
- **Package**: a slot in an offering, such as monthly or annual, holding one product per platform. Standard lookup
  keys (`$rc_monthly`, `$rc_annual`) let SDK paywalls lay them out automatically.

## Prerequisites

- Products exist in App Store Connect with exact IDs written down (skill-asc-subscriptions), and the Paid Apps
  agreement is active.
- A RevenueCat account (the user's).
- `rc` installed: `rc version` prints a version. If not, install it from RevenueCat's Homebrew tap:
  `brew install revenuecat/tap/rc`.

## Step 1: sign in and pick the project

```sh
rc auth login --oauth      # the user runs this; browser opens
rc auth status
rc projects list
```

If there is no project, **STOP**, then `rc projects create --name "My App" --use`. Otherwise
`rc projects use PROJECT_ID`.

**Check:** `rc projects list` answers with the user's projects. Don't rely on `rc auth status` alone: it reports
the profile as logged in even after the access token has expired, and then every real command fails with "The
access token has expired." If you see that, the user runs `rc auth login --oauth` again.

## Step 2: the App Store app and Apple connection

**STOP**, then create the app record in RevenueCat with only non-secret flags:

```sh
rc apps create --name "My App iOS" --type app_store --bundle-id com.example.myapp
```

Then connect it to Apple so RevenueCat can validate purchases and import products. The user runs:

```sh
rc setup apple
```

It shows the current Apple configuration, asks before creating anything, signs in to Apple (with two-factor
verification on their device), creates the keys they confirm, and uploads them to RevenueCat directly. The
user's Apple credentials go only to Apple.

**Check:** `rc apps list` shows the app; the RevenueCat dashboard shows the App Store Connect API key and in-app
purchase key as configured (ask the user to look, or use `rc open`).

## Step 3: products and the entitlement

`RC_APP_ID` below is RevenueCat's own app ID (from `rc apps list`), not Apple's numeric App ID.

```sh
rc products list
```

If products are missing, **STOP**, then create one per store product (the store ID must match exactly):

```sh
rc products create --store-id premium_monthly --type subscription --app-id RC_APP_ID --display-name "Premium Monthly"
rc products create --store-id premium_yearly --type subscription --app-id RC_APP_ID --display-name "Premium Yearly"
```

Then the entitlement, and attach both products to it:

```sh
rc entitlements create --lookup-key premium --display-name "Premium"
rc entitlements attach ENTITLEMENT_ID PRODUCT_ID_MONTHLY PRODUCT_ID_YEARLY
```

The IDs in the last command are RevenueCat's own IDs (shown by the list commands), not the store IDs.

## Step 4: offering and packages

**STOP**, show the plan (one offering, a monthly and an annual package), then after a yes:

```sh
rc offerings create --lookup-key default --display-name "Default"
rc packages create OFFERING_ID --lookup-key '$rc_monthly' --display-name "Monthly"
rc packages create OFFERING_ID --lookup-key '$rc_annual' --display-name "Annual"
rc packages attach PACKAGE_ID_MONTHLY PRODUCT_ID_MONTHLY
rc packages attach PACKAGE_ID_ANNUAL PRODUCT_ID_YEARLY
```

Verify before making it current. Both commands only read:

```sh
rc offerings verify OFFERING_ID --json
rc offerings preview RC_APP_ID --json
```

`verify` lists issues such as a package with no product or a product with no entitlement. Fix every issue.

**STOP.** Making an offering current changes what every installed copy of the app shows. After a yes:

```sh
rc offerings set-current OFFERING_ID
```

There is also `rc setup`, a guided flow that does steps 1 to 4 for the app in the current folder. It is
interactive, so the user runs it and you review the result with the read-only commands.

## Step 5: configure the SDK

Add the RevenueCat package with Swift Package Manager (`purchases-ios`, product `RevenueCat`; the URL is in
RevenueCat's install guide). Get the public key with `rc apps keys RC_APP_ID`, then configure **once** at launch:

```swift
import RevenueCat

@main
struct MyApp: App {
  init() {
    Purchases.logLevel = .debug   // remove or lower for release builds
    Purchases.configure(withAPIKey: "appl_PUBLIC_SDK_KEY")
  }
  var body: some Scene { WindowGroup { RootView() } }
}
```

If the app has its own accounts, pass the same user ID used in your backend: either
`Purchases.configure(withAPIKey:appUserID:)` at launch, or `try await Purchases.shared.logIn(userId)` after sign-in
(and `logOut()` on sign-out). Do not use emails or other personal data as the ID.

## Step 6: read access from the entitlement

One place in the app decides access, from the SDK:

```swift
let info = try await Purchases.shared.customerInfo()
let isPremium = info.entitlements["premium"]?.isActive == true
```

- Check the **entitlement**, not product IDs. New plans then work without an app update.
- Do not store "premium" in your own database as the truth; it goes stale on cancel or refund. If the backend needs
  it, use RevenueCat webhooks or its API on the server.
- Show the paywall from the current offering (`try await Purchases.shared.offerings()`, then `.current` and its
  packages), buy with `try await Purchases.shared.purchase(package: pkg)`, and offer
  `try await Purchases.shared.restorePurchases()` behind a visible Restore button.
- Prices shown in the UI come from the package's product, never from hardcoded text.

## Step 7: sandbox test

On a real device with a development or TestFlight build, signed in to a sandbox tester (Settings, App Store or
Developer section):

1. The paywall lists both packages with real prices.
2. Buy monthly. `isPremium` becomes true; the customer appears in the RevenueCat dashboard (sandbox data toggle).
3. Reinstall and restore: access returns.
4. Let it expire (sandbox renewals are fast): access goes away.
5. With accounts: sign out and in on a second device; access follows the user ID.

If offerings come back empty: Paid Apps agreement, product ID mismatch, products not attached to the offering
(`rc offerings verify`), or the Apple connection from step 2 is missing.

## With Superwall as well

Use one system to decide entitlement. A common split is Superwall for paywalls and RevenueCat for purchases and
entitlement: Superwall then needs a purchase controller that calls RevenueCat, following Superwall's RevenueCat
guide. See the document [skill-superwall-paywall](skill-superwall-paywall.md).

## Done when

- `rc offerings verify` reports no issues and the offering is current (with the user's approval).
- The app checks the `premium` entitlement in one place.
- All sandbox tests pass.
