# Rule: the $500 go/no-go ad test

From the guide ["Paid ads that pay for themselves"](ads-overview.md), section "Run your first test".

## The rule

> "For each new app, @maubaron's team ships, hires 3–5 UGC creators and spends $500 on ads. ROAS above 0.70: keep spending and improving the product. Not there after a month: move to the next app. They're fine losing money at 0.70 in the first weeks."

> "Write your kill rule down before launch, so you can't quietly move the goalposts."

## The numbers

- **Budget:** $500, or what you can lose without hurting the business.
- **Go/no-go bar:** early ROAS above 0.70. ROAS is revenue ÷ ad spend, so 0.70 means each $1 has returned $0.70 so far. Early ROAS undercounts subscriptions.
- **Decision date:** about 1 month in.
- **Longer-term bar** (@aureliuscajigas): $1 of spend that eventually returns $1.30.
- **Break-even CPI** on the first payment = install-to-paid rate × average first payment (the test plan asks for it after the store fee). Example: about 10% of installs paying a $20 average made an install worth about $2, before the store fee.

## Setup

- One ABO campaign (you set each ad set's budget). Keep CBO / Advantage+ campaign budget for scaling, and check the budget setting before you launch.
- 1–2 ad sets on $500, one per angle, 3–5 ads each.
- Daily budget per ad set: $20–50, or 2–3× target CPA if affordable.
- Broad audience, your verified optimization event, App Store (ideally a custom product page) as destination.
- 5 genuinely different concepts.

## Calculator method

Test length = budget ÷ (ad sets × daily budget). Real spend before judging an ad = 2–3× target CPA. Revenue to keep going = 0.70 × budget. See the calculator: `calc.py adtest`.

## Before you start

Ads take what your funnel already does and do more of it. Check the paywall rate (75% or more of new users reach it) and paywall conversion (about 1 in 10 buy) first; far below these, more traffic just means more people leaving.

## When to apply it

The first time you buy ads for an app. No on-off switching, no big daily edits, no extra days for losers. For judging single ads inside the test, see the document [rule-judge-and-scale-ads](rule-judge-and-scale-ads.md).
