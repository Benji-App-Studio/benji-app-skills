# Create auto-renewable subscriptions with asc

This is a procedure for the user's coding agent. It assumes the document [skill-asc-setup](../../benji-launch/references/skill-asc-setup.md) is done and you know
the app's numeric App ID (`APP_ID` below). After this skill, wire the products to a paywall with the document
[skill-superwall-paywall](skill-superwall-paywall.md) or [skill-revenuecat-setup](skill-revenuecat-setup.md).

Commands were checked against `asc` 6.3.0. Run `--help` on a command once before you rely on it if the user
has a newer version.

## Rules for the agent

- Every create, price or availability command changes the user's App Store Connect account. **STOP** before
  each one, show the exact command and what it will create, and wait for a clear yes. Batching is fine if the
  user approves the batch.
- Use `asc --read-only ...` for every list, view and validate step.
- Some choices cannot be undone. Say so out loud each time:
  - **Product IDs are permanent.** Even a deleted product's ID can never be reused in the same app.
  - **Family Sharing (`--family-sharable`) cannot be turned off** once enabled.
  - A price change on a live subscription affects existing subscribers (Apple may require their consent for
    increases). Get it right before launch.
- Never handle secrets. Subscriptions need none.

## Prerequisites (check these with the user first)

1. **Paid Apps agreement is Active** in App Store Connect (Business section), with banking and tax forms complete.
   Without it, products exist but the app loads an empty product list. This is the most common reason a paywall
   shows no prices. Only the Account Holder can accept the agreement; it is their action, not yours.
2. The app record exists and its bundle ID matches Xcode.
3. A plan on paper. Decide this with the user before creating anything:

| Decision | Recommendation |
|---|---|
| Group | One group, for example reference name `premium`. Put every duration of the same access level in it, so users switch plans instead of holding two subscriptions. |
| Products | Usually two to start: weekly or monthly, plus yearly. A lifetime unlock is a non-consumable in-app purchase, not a subscription. |
| Product IDs | Short, lowercase, snake_case, no prices or dates inside: `premium_monthly`, `premium_yearly`. Reverse-domain IDs like `com.example.app.premium_yearly` also work. Pick one style and keep it. |
| Prices | A base price in one territory, then let Apple equalize the rest. |
| Trial | A free trial is an **introductory offer** on a product, not a separate product. |
| Level order | Inside a group, rank the products by value (yearly usually above monthly) so upgrades and downgrades behave correctly. |

Write the plan into the project notes, including the exact product IDs. The paywall SDK has to use the same
strings, character for character.

## Step 1: look before you create

```sh
asc --read-only subscriptions groups list --app APP_ID --output table
asc --read-only subscriptions list --app APP_ID --output table
asc --read-only subscriptions pricing summary --app APP_ID --output table
```

**Check:** nothing with the planned product IDs exists yet, or you are completing a half-made setup.

## Step 2: create the group

**STOP**, then:

```sh
asc subscriptions groups create --app APP_ID --reference-name "premium"
```

Note the returned group ID (`GROUP_ID`). The group also needs a localized display name that users see, such as
"Premium". Use the version-scoped commands (the older group localization commands are deprecated):

```sh
asc subscriptions groups versions create --group-id GROUP_ID
asc subscriptions groups versions localizations create --version-id GROUP_VERSION_ID --name "Premium" --locale "en-US"
```

`GROUP_VERSION_ID` is returned by the first command (or listed by `asc subscriptions groups versions list --group-id GROUP_ID`).
`--custom-app-name` optionally sets the app name shown with the group.

## Step 3: create each product

You can create products one piece at a time (more control) or with the one-shot `setup` command.

### Option A: one piece at a time

**STOP**, then for each product:

```sh
asc subscriptions create --group-id GROUP_ID --reference-name "Premium Yearly" --product-id "premium_yearly" --subscription-period ONE_YEAR
```

Periods accepted: `ONE_WEEK`, `ONE_MONTH`, `TWO_MONTHS`, `THREE_MONTHS`, `SIX_MONTHS`, `ONE_YEAR`. Do not add
`--family-sharable` unless the user asked for it and understands it is permanent.

Then add the user-facing name and description through a subscription version:

```sh
asc subscriptions versions create --subscription-id SUB_ID
asc subscriptions versions localizations create --version-id VERSION_ID --locale "en-US" --name "Premium Yearly" --description "All features, billed once a year"
```

### Option B: one-shot setup

`setup` creates or completes a subscription with its group, localization, review screenshot, price and
availability in one command, then reads Apple's state back to verify it:

```sh
asc subscriptions setup --app APP_ID \
  --group-reference-name "premium" \
  --reference-name "Premium Monthly" \
  --product-id "premium_monthly" \
  --subscription-period ONE_MONTH \
  --price "9.99" --price-territory "United States" \
  --territories "US,Canada" \
  --review-screenshot ./review/paywall.png \
  --locale en-US --display-name "Premium Monthly" --description "All features, billed monthly" \
  --group-locale en-US --group-display-name "Premium"
```

Show the user the full command and every value before running it. The localization flags on `setup` use
Apple's older localization resources. They still work, but prefer Option A's version-scoped commands for later
edits.

**Check:** `asc --read-only subscriptions list --group-id GROUP_ID --output table` lists each product.

## Step 4: prices

Prices are set per territory as Apple **price points**, not free-form numbers. Look first:

```sh
asc --read-only subscriptions pricing price-points list --subscription-id SUB_ID --territory "United States"
```

Then preview an equalized price matrix from one base price, and apply it only after approval:

```sh
asc subscriptions pricing equalize --subscription-id SUB_ID --base-price "9.99" --dry-run
```

To set one territory's price (after approval):

```sh
asc subscriptions pricing prices set --subscription-id SUB_ID --price "9.99" --territory "United States"
```

`--price-point PRICE_POINT_ID` picks an exact point from the list instead of a customer price.

Availability decides where the product can be bought. Look, then set it after approval:

```sh
asc --read-only subscriptions pricing plan-availability show --subscription-id SUB_ID
asc subscriptions pricing plan-availability set --subscription-id SUB_ID --plan-type UPFRONT --territories "United States,Canada" --confirm
```

The older `availability` commands are being phased out in favour of `plan-availability`.

**Pricing sense check with the user:** the yearly plan normally shows a clear saving against twelve months
of the monthly plan. Make sure the paywall copy you plan does not promise a bigger saving than the real numbers.

## Step 5: free trial (introductory offer)

**STOP**, then:

```sh
asc subscriptions offers introductory create --subscription-id SUB_ID --territory "USA" --offer-duration ONE_WEEK --offer-mode FREE_TRIAL --number-of-periods 1
```

An introductory offer is per territory. Check `asc subscriptions offers introductory --help` for the bulk
`import` form if the user sells in many countries. Each user gets an introductory offer only once per group.

## Step 6: review screenshot

Every subscription needs a screenshot for App Review that shows the purchase screen (the paywall) as users will
see it. Make it on a simulator or device, as PNG or JPEG with no transparency, at a real App Store screenshot size
(for example 1290x2796 for iPhone):

```sh
asc subscriptions review screenshots create --subscription-id SUB_ID --file ./review/paywall.png
```

asc warns (and still uploads) if the size matches no App Store size or the image has an alpha channel. Fix the
file rather than ignoring the warning; App Store Connect may reject it later.

## Step 7: validate

```sh
asc --read-only validate subscriptions --app APP_ID --output table
```

This flags missing localizations, missing prices, missing availability, missing review screenshots and similar.
Each product should end in the **Ready to Submit** state. That is the correct state before the first submission;
"Missing Metadata" means something above is incomplete.

## Step 8: submit with the app version

- **The first subscriptions must be submitted together with an app version** that contains the purchase flow.
  `asc review submit` (used in the document skill-asc-release) adds only the app version, so for this first
  release use one of these two routes:
  - **Browser (simplest):** the user opens the app version page in App Store Connect, adds the subscriptions in
    the In-App Purchases and Subscriptions section, then submits there.
  - **asc, step by step** (each line after the first two changes the account; the last one submits to Apple):

    ```sh
    asc --read-only validate --app APP_ID --version "1.2.0" --platform IOS
    asc --read-only validate subscriptions --app APP_ID
    asc versions attach-build --app APP_ID --version "1.2.0" --build-number "45"
    asc review submissions-create --app APP_ID --platform IOS
    asc review items add --submission SUBMISSION_ID --item-type appStoreVersions --item-id VERSION_ID
    asc review items add --submission SUBMISSION_ID --item-type subscriptionGroupVersions --item-id GROUP_VERSION_ID
    asc review items add --submission SUBMISSION_ID --item-type subscriptionVersions --item-id SUBSCRIPTION_VERSION_ID
    asc --read-only review items list --submission SUBMISSION_ID
    asc review submissions-submit --id SUBMISSION_ID --confirm
    ```

    Add one `subscriptionVersions` line per product. The version IDs come from
    `asc --read-only subscriptions versions list --subscription-id SUB_ID` and
    `asc --read-only subscriptions groups versions list --group-id GROUP_ID`.
- **STOP** before any submission. It goes to Apple. Show the user the item list first.
- Later subscriptions or changes can be submitted on their own once the app has an approved subscription.

## Step 9: test before you submit

- Sandbox testers are made in App Store Connect (Users and Access, then Sandbox). The user creates them;
  any unused email address works, and email providers that support plus-addressing make this easy.
- On the device, sign in to the sandbox account in Settings (App Store, or Developer, depending on iOS version),
  not in the regular Apple ID.
- Products can take time to appear after creation. If the paywall is blank, check in this order: Paid Apps
  agreement, product ID spelling, product state, then wait a few hours.
- In sandbox, renewals are accelerated (a month lasts minutes), so you can watch a renewal and an expiry quickly.

## Done when

- Group and products exist with the planned IDs, every product is Ready to Submit, and
  `asc validate subscriptions` passes.
- The product IDs in the project notes match App Store Connect exactly.
- A sandbox purchase works in a development or TestFlight build.
