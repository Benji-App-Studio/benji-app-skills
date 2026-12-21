# Rule: fix the broken number, judge on revenue per install

From the guide ["Onboarding, paywalls, pricing and retention"](paywalls-overview.md), section "Test in the right order".

## The rules

> "Fix the broken number. Weak view-to-download is a content problem, a weak paywall rate is an onboarding problem, and weak paywall conversion is an offer problem."

> "Judge on revenue per install or ARPU at a fixed day (30 or 90), plus conversion to paying. A cheaper plan or a trial can lift conversion and still cut revenue."

## Match testing to your stage (@WasimShips's guide)

| Revenue | What to do |
|---|---|
| Under $10K a month | Don't over-test. Build one proven archetype well; spend your time on distribution and retention |
| $10K–$50K a month | 1 test a week, starting with the safety line, the "Continue" button, plan order and font sizes |
| $100K+ a month | Design and packaging first, then how plans are presented, and price last |

Alex Slater ranks the levers the other way round: colors, wording and photos at maybe 5–10% gains, price at 20–100%, so he goes after price first. Both camps change one thing at a time and judge on revenue.

## How to read a result

- Wait for billing and renewals before you judge trials and weekly plans.
- Watch for cannibalization, and compare the same countries, traffic sources and dates.
- Don't call a winner on a handful of purchases. Wait for statistical significance.
- Don't send all your traffic to one price after a few days, and treat a 1-cent ARPU gap as a tie.
- Set guardrails: refunds, same-day cancellations, your rating.
- Measure first: check dashboards against App Store Connect sales (a tracking error once showed 80%+ conversion when the real figure was about 6.5%).
- Keep going: Cal AI ran 100+ paywall tests, and @jakecastilloooo suggests testing 5 things a month. Retest old winners as your audience shifts.

## The test plan, in one line each

One change only; split 50/50 (or 34/33/33 for 3 prices); primary metric revenue per install by day 30 or 90; run until at least a set number of days and purchases per version (not one viral day); ship if primary is up and no guardrail is down, else revert.

## Your first 8 tests, in order

1. Paywall timing. 2. Value before price. 3. Plan mix. 4. Archetype. 5. The safety line and a "Continue" button. 6. One exit offer. 7. Trial: none, 3-day, 7-day or paid, once people pay without one. 8. Price: competitors' winning price points and a wide spread (say $29.99, $39.99 and $69.99 a year).

## When to apply it

Before every paywall or price test, and when you read its result. For the funnel targets that tell you which number is broken, see the document [rule-three-ratios](../../benji-numbers/references/rule-three-ratios.md).
