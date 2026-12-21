# Onboarding, paywalls, pricing and retention: Test in the right order

## Test in the right order

### Measure first
- **A subscription tool.** RevenueCat, Superwall and Adapty are the names that come up. @ereniroh sees RevenueCat as the stable choice with reliable data, and Superwall as stronger for paywall targeting and experiments but prone to outages and bugs. He'd start on Superwall and settle on RevenueCat later. @jakecastilloooo notes that 2 paywall providers dominate because they work.
- **Events on every screen:** viewed, plan picked, purchase started, completed, payment sheet canceled, closed, each saved with the variant (which version the user saw) and traffic source.
- **A sanity check.** @rossark0 announced 80%+ paywall conversion. A tracking error was hiding the real figure of about 6.5%. Check dashboards against App Store Connect sales.
- **A test log,** kept by hand in a spreadsheet so you actually read the data, as @WasimShips recommends.

Paid ads also need attribution (knowing which ad drove which purchase). [The ads guide](../../benji-grow/references/ads-overview.md) covers it.

### What to test first
Fix the broken number. Weak view-to-download is a content problem, a weak paywall rate is an onboarding problem, and weak paywall conversion is an offer problem. Then match your stage, following @WasimShips's paywall guide, which draws on Superwall's results:
- **Under $10K a month:** don't over-test. Build one proven archetype well and spend your time on distribution and retention. He admits he once spent 2 weeks polishing a paywall when the app had just 50 daily users.
- **$10K–$50K a month:** 1 test a week, starting with the safety line, the "Continue" button, plan order and font sizes.
- **$100K+ a month:** design and packaging first (layout, visual cues, trial length), then how plans are presented, and price last, since price tests are harder to run and usually move less.

Emma's record is a useful check. Its wins came from an early paywall, a mini lesson and testing competitors' prices. Prettier design, a commitment screen and a speech-analysis step did little or nothing.

Alex Slater ranks the levers the other way round. He puts colors, wording and photos at maybe 5–10% gains and price at 20–100%, so he goes after price first. The two camps agree more than it seems: Emma's big wins included competitors' prices, and both sides change one thing at a time and judge on revenue.

### Set up a price test in Superwall
This is Alex Slater's walkthrough for a test of 3 yearly prices ($29.99, $39.99 and $69.99). [The build guide](../../benji-build/references/build-overview.md) covers the build side: agreements, product IDs and sandbox testing.
1. **Create one product per price in App Store Connect.** Open your app, then Subscriptions, then your subscription group. For each price, enter a reference name (only you see it), a product ID you'll recognize, such as `yearly_39` (the code your paywall uses to find the plan), the duration, availability in every region and the price. Add a display name and description for each language, and a screenshot and note for the reviewer. On a hard paywall, say that nothing in the app works before paying.
   *Your app › Subscriptions: click Create to make the subscription group. Screenshot: Adapty's documentation*
   *Create Subscription: the reference name (only you see it) and the product ID your paywall uses. Screenshot: Adapty's documentation*
   *Subscription Price: pick the base country and the price; Apple fills in the other countries. Screenshot: Adapty's documentation*
   *Add App Store Localization: the display name and description for each language. Screenshot: Superwall's blog*
2. **Mind the first submission.** A new group needs its own display name, and its first subscription has to go to review together with an app version.
3. **Connect Superwall to App Store Connect** and import the products, or add each one by its product ID. If the price or trial doesn't come through, type it in (trial: none). Slater let an AI agent with control of his computer click through this step.
   *Superwall › Products › Add Product: the App Store product ID, with the trial and price typed in if they don't sync. Screenshot: Superwall's documentation*
4. **Build one paywall,** from a Superwall template if you like, with a single product on it.
   *Superwall › Paywalls › New Paywall › Use Template. Screenshot: Superwall's documentation*
   *In the paywall editor › Products: set the Primary product; leave the others empty for a single-product paywall. Screenshot: Superwall's documentation*
5. **Duplicate it once per price** and swap only the product. Same layout, words and images, so the price is the only difference.
   *Paywalls list: Duplicate under the paywall, once per price. Screenshot: Superwall's documentation*
6. **Put every version in one Superwall campaign** (its rules for which paywall shows, where and to whom), attached to the moment your paywall appears, such as the end of onboarding. Split traffic evenly (34%, 33%, 33%); Superwall assigns each user at random. If your app doesn't open the paywall yet, ask your AI coding agent to wire a button on the last onboarding screen to Superwall, then test it on a phone.
   *Campaign › audience › Paywalls: click the pencil on each percentage and set the split (34 / 33 / 33 for 3 prices). Screenshot: Superwall's documentation*
7. **Set up the exit offer** as its own campaign, triggered when a transaction is abandoned. Start from a discount template and attach a cheaper product, such as about $20 a year.
   *Exit-offer campaign › Add Placement: choose transaction_abandon as the event (the docs' example shows paywall_decline). Screenshot: Superwall's documentation*
8. **Leave it running,** then compare ARPU and proceeds for each version, as below.

### How to read a result
- Judge on revenue per install or ARPU at a fixed day (30 or 90), plus conversion to paying. A cheaper plan or a trial can lift conversion and still cut revenue, as Reset's trial test showed. In Superwall, read ARPU and proceeds before conversion.
- Wait for billing and renewals before you judge trials and weekly plans.
- Watch for cannibalization, and compare the same countries, traffic sources and dates.
- Don't call a winner on a handful of purchases. Small samples swing by luck.
- Wait for statistical significance (enough data that the gap is unlikely to be luck). Alex Slater's warning: one viral video that reaches older Facebook users, who spend more readily, can make a $60 plan look like the winner for a day and still lose over a few weeks. So don't send all your traffic to one price after a few days, and treat a 1-cent ARPU gap as a tie.
- Set guardrails: refunds, same-day cancellations, your rating.
- Keep going. Cal AI ran 100+ paywall tests; @jakecastilloooo assumes your first paywall is wrong and suggests testing 5 things a month. Retest old winners as well: Slater says your audience shifts as your marketing does (toward Gen Z, say, or YouTube viewers).

**Paywall test plan**
```text
PAYWALL TEST PLAN
Test name: ______   Start date: ______   Owner: ______
1. Broken number: view-to-download / paywall rate / paywall
   conversion / trial-to-paid / renewals. Now: ____  Target: ____
2. Hypothesis: "If we change ____, then ____ will rise, because ____."
3. One change only. Control: ______   Variant: ______
4. Who sees it: new users only? Countries: ____ Sources: ____ Split: 50/50
5. Primary metric: revenue per install by day ____ (30 or 90 for trials)
6. Secondary: paywall conversion, trial starts, trial-to-paid, plan mix
7. Guardrails (stop if worse): refunds, same-day cancels, rating
8. Run until: at least ____ days AND ____ purchases per version (not one viral day)
9. Decision: ship if primary is up and no guardrail is down; else revert
10. Result / what we learned / next test: ______
```

**Your first 8 tests, in order**
1. Paywall timing: right after the first win, versus where it sits now.
2. Value before price: a demo, a mini lesson or a short teaching video.
3. Plan mix: weekly plus yearly versus monthly plus yearly, annual pre-selected.
4. Archetype: bullet list (control) versus journey or before/after.
5. The safety line and a "Continue" button.
6. One exit offer: the close drawer or the abandoned-payment offer.
7. Trial: none, 3-day, 7-day or paid, once people pay without one.
8. Price: competitors' winning price points and a wide spread (say $29.99, $39.99 and $69.99 a year).
