# Set up a Superwall paywall, campaign and placements

This is a procedure for the user's coding agent. Superwall shows paywalls that you can change from its
dashboard without shipping a new app version, and runs experiments between them. It sits on top of the App Store
products from the document [skill-asc-subscriptions](skill-asc-subscriptions.md), so do that first.

Commands were checked against the `superwall` CLI 1.4.0 (`superwall --version`) and the Superwall iOS SDK docs
(SuperwallKit, Swift). For React Native, Expo or Flutter, follow the matching Superwall SDK guide; the concepts
and the checks below stay the same.

## Rules for the agent

- **The user signs in.** `superwall login` opens their browser. Never use `superwall login --api-key` and never
  ask for any Superwall key in chat.
- The **public API key** (starts with `pk_`) is designed to ship inside the app, so it can live in the app's code
  or config. Still let the user copy it from the dashboard into the file themselves. Any other key or token is
  a secret: never print, store or commit it.
- Superwall settings are **live monetization settings**: changing a campaign, its audience or a paywall can change
  what paying users see within minutes. **STOP** before every create or change (CLI, dashboard tools or an MCP
  server). Describe the change first, use `--dry-run` where offered, and wait for a yes.
- Read-only commands you can run freely: `superwall whoami`, `superwall apps list`, `superwall products list`,
  `superwall entitlements list`, `superwall campaigns list`, `superwall paywalls list`, `superwall doctor`.
- Do not use `superwall asc ...` (it acts on App Store Connect through Superwall). Use the asc skills instead.

## The concepts in one minute

- **Product**: an App Store product ID, such as `premium_yearly`. It must match App Store Connect exactly.
- **Entitlement**: what a purchase unlocks, for example `premium`. Every product that unlocks the full app grants
  the same entitlement.
- **Paywall**: the screen design (headline, benefits, plan picker, button, legal links).
- **Placement**: a named moment in the app where a paywall *may* show, such as `onboarding_complete`. The app
  registers placements; it does not decide whether a paywall shows.
- **Campaign**: the rules on the dashboard. Which placements, which audience, which paywall (or an A/B test between
  paywalls), and what percentage of users see it.

The app asks "the user reached this moment"; the dashboard answers "show this paywall, or let them through".

## Prerequisites (in this order)

1. Apple Developer Program membership and an **Active Paid Apps agreement** with banking and tax done.
2. App record in App Store Connect, bundle ID equal to Xcode's.
3. Subscription products created and Ready to Submit (see the document skill-asc-subscriptions).
4. A Superwall account and project for the app.
5. A sandbox tester account (App Store Connect, Users and Access, Sandbox).

Skipping the order is the usual reason for a blank paywall.

## Step 1: CLI and sign-in

Install the CLI with npm if `superwall --version` prints nothing:

```sh
npm install -g superwall
superwall --version
superwall login      # the user runs this; it opens the browser
superwall whoami
superwall apps list
```

If the account has more than one project, the product, entitlement and campaign commands below refuse with
"Multiple projects found. Pass --project <id>." Take the project's id from `superwall apps list` and add
`--project PROJECT_ID` to each of them (it does no harm when there is only one project).

Superwall also publishes agent skills and an MCP server. If the user wants them: `superwall skills` installs
the skills, and the docs at https://superwall.com/docs/llms-ios.txt are written for agents. An MCP server that can
edit the dashboard falls under the same STOP rule as the CLI.

**Check:** `whoami` shows the user's account; `apps list` shows the app (or nothing yet).

## Step 2: products and entitlement

List first:

```sh
superwall products list --project PROJECT_ID
superwall entitlements list --project PROJECT_ID
```

If they are missing, **STOP**, then add them on the Superwall dashboard with the user: create the entitlement
(`premium`), add each App Store product by its exact product ID (the dashboard can import them from App Store
Connect), and attach the entitlement to each product. The CLI also has `products create` and `entitlements create`,
but check `superwall products --help` first and preview with `--dry-run`; do not use them to invent prices that
differ from App Store Connect.

**Check:** each product ID in Superwall equals the App Store Connect product ID, character for character, and each
grants `premium`.

## Step 3: design the paywall (dashboard)

Build the paywall in the Superwall editor (or start from a template). A paywall that converts usually has:

- A headline that names the outcome the user just said they want during onboarding, not the brand.
- Three short benefits.
- A plan picker with the yearly plan pre-selected and labelled as the best value, with the saving computed from
  real prices.
- Trial copy that is exact: trial length, then the price and period after the trial, and that it renews
  automatically until cancelled.
- A **Restore Purchases** button, and links to **Terms of Use** and **Privacy Policy**. App Review checks for these.
- Prices come from the products (the editor's product variables), never typed as fixed text.

**STOP** before publishing the paywall.

## Step 4: campaign and placements

Name placements after the moment, in snake_case: `onboarding_complete`, `tapped_premium_feature`,
`settings_upgrade`, `winback_offer`. Start with one or two.

```sh
superwall campaigns list --project PROJECT_ID
superwall campaigns create "Main" onboarding_complete --project PROJECT_ID --dry-run
superwall campaigns placement CAMPAIGN_ID tapped_premium_feature --project PROJECT_ID --dry-run
```

`campaigns create` takes the campaign name and a first placement; `campaigns placement` adds a placement to an
existing campaign (positional syntax from `superwall campaigns --help`; check it in your version). Run each without
`--dry-run` only after a yes. On the dashboard, attach the paywall and set
the audience to 100% of users for now.

New campaigns may start inactive so you can review them. Turning a campaign on is a live change: **STOP** and let
the user decide.

## Step 5: install and configure the SDK

Swift Package Manager: add the Superwall iOS package (product `SuperwallKit`), using the repository URL from
Superwall's iOS install guide. Then configure **once**, at launch:

```swift
import SuperwallKit

@main
struct MyApp: App {
  init() {
    Superwall.configure(apiKey: "pk_PUBLIC_KEY_FROM_DASHBOARD")
  }
  var body: some Scene { WindowGroup { RootView() } }
}
```

`superwall integrate` can do the SDK setup for the user's project (it is agent-driven and edits files);
`superwall integrate --skill` prints its playbook instead of running, which is a good way to review what it would
do. Run `superwall doctor` afterwards (read-only).

If the app has its own accounts, call Superwall's identify method with the same user ID used elsewhere (for
example the backend user UUID) right after sign-in, so purchases follow the user.

## Step 6: register placements, gate through them

At each moment, register the placement and put the gated feature inside the closure. If the user has access, or
the campaign decides not to show a paywall, the closure runs straight away; otherwise it runs after a purchase.

```swift
Button("Start workout") {
  Superwall.shared.register(placement: "tapped_premium_feature") {
    navigation.startWorkout()
  }
}
```

Rules:

- Gate through `register`. Do not scatter `if isPremium` checks that decide whether to show a paywall; the
  dashboard should own that decision.
- Keep **one** source of truth for access, derived from the SDK's `subscriptionStatus`:

  ```swift
  switch Superwall.shared.subscriptionStatus {
  case .active(let entitlements): isPremium = !entitlements.isEmpty
  case .inactive, .unknown: isPremium = false
  }
  ```

  Use it only for display (badges, hiding ads). Never store "premium" as a flag in your own database as the truth;
  it goes stale when users cancel or get refunds.
- No hardcoded prices or product IDs in the UI. The paywall reads them from the products.
- If the user also uses RevenueCat, Superwall needs a purchase controller that hands purchases to RevenueCat.
  Follow Superwall's RevenueCat guide and keep only one of them deciding entitlement.

## Step 7: sandbox test

On a real device with a development or TestFlight build, signed in to the sandbox account (Settings, App Store or
Developer section):

1. Reach the placement. The paywall shows real prices.
2. Buy the yearly plan. The feature unlocks; the paywall does not appear again at that placement.
3. Delete and reinstall, tap Restore. Access returns.
4. Let the sandbox subscription expire (sandbox renewals are fast), or cancel it. Access goes away.
5. Airplane mode: the app does not crash, and the gated feature stays locked or shows a sensible message.
6. VoiceOver reads the paywall in a sensible order; text is readable at large Dynamic Type sizes.

**Blank paywall, in this order:** Paid Apps agreement not active; product ID mismatch; campaign inactive or
placement not in it; products not yet propagated (wait a few hours). `superwall doctor` helps with the middle two.

## Done when

- Products and entitlement match App Store Connect; the paywall has trial terms, restore and legal links.
- Placements are registered at the planned moments and gate the features.
- Every sandbox test above passes, and the user has approved making the campaign live.
