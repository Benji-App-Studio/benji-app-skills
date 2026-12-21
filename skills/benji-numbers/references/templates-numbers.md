# Templates: Know your numbers and run it like a business

## Know your numbers and run it like a business

#### LTV and payback calculator (Template)

```
LTV AND PAYBACK CALCULATOR
Copy into a sheet. One row per line. Mark every input you guessed.

| Line | What it is / formula in words                              | Yours |
|------|------------------------------------------------------------|-------|
| A    | Price per billing period (week, month or year)              |       |
| B    | Store fee % (30% in most countries; 15% in the Small        |       |
|      | Business Program and after a subscriber's first year)       |       |
| C    | Refund % (refunded sales ÷ all sales, last 90 days)         |       |
| D    | Other % taken from revenue (affiliates, payout fees,        |       |
|      | tax if your price includes it)                              |       |
| E    | Variable cost per payer per period (AI calls, servers,      |       |
|      | per-conversion measurement fees)                            |       |
| F    | Net per period = A x (1 - B) x (1 - C) x (1 - D) - E        |       |
| G    | Periods a payer stays = 1 ÷ churn per period                |       |
|      | (replace with your cohort data once you have it)            |       |
| H    | LTV = F x G                                                 |       |
| I    | Acquisition spend in the period (ads, creators, agencies)   |       |
| J    | New payers from that spend                                  |       |
| K    | CAC = I ÷ J                                                 |       |
| L    | LTV ÷ CAC = H ÷ K (must stay above 1 after all costs)       |       |
| M    | Payback = paid periods until cumulative net revenue per     |       |
|      | payer passes K (quick estimate: K ÷ F), plus the store's    |       |
|      | payout delay (up to about 2.5 months on the App Store)      |       |
| N    | Break-even ROAS on gross = A ÷ F (price ÷ what you keep)    |       |
| O    | Break-even CPI = install-to-paid % x F (first period only)  |       |
| P    | Net revenue per 1,000 views = installs per 1,000 views      |       |
|      | x install-to-paid % x F                                     |       |
```

#### Weekly metrics dashboard (Template)

```
WEEKLY DASHBOARD
App: ________   Week of: ________
For each line: this week / last week / 4-week average / target

ACQUISITION
- Spend by channel (ads, creators, agencies, tools):
- Views (content + ads):
- Installs (paid / organic):
- Installs per 1,000 views (target about 5):
- Cost per install, paid only:

FUNNEL
- Onboarding finished (% of installs):
- Paywall viewed (% of installs, target 75%+):
- Trial started (% of paywall views):
- Paid (% of paywall views, target 10%+):
- Trial-to-paid (only trials that ended this week):
- Install-to-paid (% of installs that paid):

MONEY
- Gross revenue:
- Net revenue (after store fee, refunds, tax, commissions):
- New MRR / lost MRR / total MRR:
- Refunds (count and $):
- Paid CAC (paid spend ÷ new payers from paid):
- Blended CAC (all spend ÷ all new payers):
- MER (total revenue ÷ total marketing spend):
- ROAS on net revenue, day 7 and day 30:

RETENTION (latest cohorts old enough to judge)
- Day-7 and day-30 active (% of cohort):
- Weekly-plan churn / annual renewal rate:
- Payback week (cumulative net revenue per install > CPI):

CONTENT
- Posts published / creators active:
- Best post (views, installs, payers):
- Net revenue per 1,000 views:

CASH
- Cash in bank / payouts due in the next 30 days:
- Spend already committed for the next 30 days:
- Tax set aside this week:

NOTES
- What changed this week (releases, prices, campaigns):
- Anything too good or too bad to be true? Raw data checked? (y/n)
```

#### Weekly pulse prompt (Prompt)

```
You are the analyst for my app [name]. Attached: the last 8 weeks of exports from [ad platforms], [subscription tool], [App Store Connect] and my content log.

1. Fill in this weekly dashboard for each week: [paste template].
2. Flag any metric outside its range over the previous 4 weeks, and say when a sample is too small to trust.
3. Compare my funnel with these targets: about 5 installs per 1,000 views, 75% reaching the paywall, 10% of those paying. Name the first step that falls short.
4. Calculate paid CAC, blended CAC, MER, day-7 ROAS on net revenue and each mature cohort's payback week. Show your math.
5. Suggest up to 3 tests for the weakest step, each with a hypothesis, spend limit, judge date and kill result.

Rules: no cause and effect from timing alone. Say what data would confirm it. Write "unknown" instead of guessing.
```

#### Kill, keep or scale checklist (Checklist)

```
BEFORE THE TEST
[ ] Hypothesis written: who wants this, and why
[ ] Setup written: app version, channel, creators or ads, angle
[ ] Cash I can afford to lose: $______   Judge date: ______
[ ] Tracking checked end to end with one real purchase
[ ] Rules below agreed before any results come in

KILL IT (or move to the next app) IF, at the judge date:
[ ] 3 to 5 clearly different angles or creators showed no sign of life
[ ] Installs per 1,000 views stayed far below about 5 across those angles
[ ] Paid tests stayed under about 0.70 ROAS for a month, with no upward trend
[ ] The cheapest realistic CAC in your channel is above what a payer is worth,
    and you can't change price, plan mix or conversion
[ ] You're inventing new reasons to wait

KEEP AND FIX IF:
[ ] People install, but under 75% reach the paywall: fix onboarding
[ ] They reach the paywall, but under 10% pay: fix the offer, paywall or product
[ ] They pay, but day-7/day-30 use or renewals are weak: fix the product
    before you buy more traffic
[ ] ROAS is below break-even but improving test after test: keep working
    the levers (onboarding, price, creatives)

SCALE IF ALL ARE TRUE:
[ ] Ratios at or near target for 2+ weeks
[ ] Cohorts whose trials have ended show LTV above CAC after all costs
[ ] Payback fits the cash you have now, not next month's sales
[ ] The win repeats across several creators or ads, not one viral post
[ ] One person owns the channel, and it gets reviewed every week
```

#### Finance sheet prompt (Prompt)

```
You are the bookkeeper for my app business, [name]. You have read-only access to [bank account], [Stripe] and [App Store Connect payouts and proceeds]. Never move money.

1. Keep a Google Sheet with one row per transaction: date, source, amount, currency, category (store payout, web sales, ads, creators, salaries and contractors, software, AI and servers, tax, other), app, note.
2. Each week, add new transactions, match every App Store payout to its proceeds report, and list anything you can't match.
3. Each month, add a tab with profit and loss by app and by channel, and the tax set-aside at [X]% of net revenue (a rate I'll confirm with my accountant).
4. Alert me when: cash covers less than [60] days of committed spend; any software bill rises more than [20]% in a month; 2 tools seem to do the same job; a creator or channel has no matching revenue after [30] days.

Rules: write "unknown" instead of guessing a category. Show your math. Flag anything that looks like a tax question for my accountant.
```

#### Weekly founder review (Template)

```
WEEKLY REVIEW
30 minutes. Notes written the night before.

1. NUMBERS (10 min)
   Dashboard filled in? Biggest move vs the 4-week average:
   Anything that looks too good or too bad? Raw data checked?

2. BOTTLENECK (5 min)
   First step below target (views > installs > paywall > paid > retained):
   One change that would move it:

3. TESTS (5 min)
   Test / prediction / result / decision (kill, keep, scale)
   by the rule set before it started:

4. CUSTOMERS (5 min)
   3 things users said this week (reviews, support, DMs):
   Did I use my own app from a fresh install this week?

5. MONEY (3 min)
   Cash in bank / spend committed for 30 days / payouts due /
   tax set aside?

6. NEXT WEEK (2 min)
   One main bet, its owner and its deadline:
   One thing I'm stopping:
   Sleep and energy this week (1-10):
```

#### Freelancer job post and milestone plan (Template)

```
JOB POST
Title: [outcome] for my [SwiftUI / Expo] iPhone app ([about N] days)
The app: [what it does and for whom] · live: [App Store link or "not yet"]
The job: [one outcome]
Done means: [what I can check on my phone, with a TestFlight build]
Out of scope: [what not to touch]
Stack: [SwiftUI / Expo] · [Firebase / Supabase / none] · [RevenueCat / Superwall]
Budget: [fixed price], paid in [2–4] milestones · deadline: [date]
To apply: send App Store links to apps you built, and start your reply with the word "[code word]"

PAID TEST (before the main job)
Task: [a 2–4 hour task in my real codebase]
Pay: [their normal rate] · due: [date]
I'm checking: questions before coding, small commits, a build that runs on my phone

MILESTONES
1. [deliverable] · [amount] · due [date] · I accept when: [the test on my phone]
2. [deliverable] · [amount] · due [date] · I accept when: [the test on my phone]
3. Handover · [amount] · due [date] · I accept when: code merged, README, list of services and keys, access removed

AGREEMENT CHECKLIST
[ ] Scope, price, milestones and deadline in writing
[ ] All code, designs and files assigned to [me / my company] on payment
[ ] My code, data and users' data kept confidential
[ ] Repo, App Store Connect, backend and RevenueCat stay in my name, smallest role each
[ ] No shared passwords; access removed and keys rotated at the end
[ ] Tax form collected if my accountant says I need one: [W-9 (US) / W-8BEN (outside the US)]
```

#### Business and legal setup checklist (Checklist)

```
BUSINESS AND LEGAL SETUP · [app]
Seller: [individual for now / company: type, where]
I'll form a company when: [first $1,000 month / first contract / a buyer or partner]

MONEY
[ ] Tax ID for the company (in the US, an EIN, free on irs.gov)
[ ] Business bank account: [bank]
[ ] One card for ads, tools, AI and contractors, nothing personal on it
[ ] Tax set-aside: [X]% of every payout, rate from my accountant
[ ] One hour with an accountant: [date]

APPLE
[ ] Paid Applications Agreement active
[ ] Bank account and tax form done in App Store Connect, Business
[ ] Small Business Program applied: [date]

APP LEGAL PAGES
[ ] SDK list: [Meta SDK, analytics, crash reporting, RevenueCat or Superwall, AI provider, sign-in]
[ ] Privacy policy at [URL on my own domain], matching the SDK list
[ ] App Privacy answers in App Store Connect match the policy
[ ] Terms of Use (EULA) linked on the paywall and in the description: [my own / Apple's standard]
[ ] Account deletion inside the app (only if people can sign up)

PEOPLE
[ ] Contractor agreement with IP assignment and confidentiality: [link]
[ ] Creator agreement from the creators guide: [link]
[ ] Any equity in writing, with vesting and a cliff, checked by a lawyer

NAME
[ ] Searched the App Store, USPTO, TMview, the .com and the handles: [date]
[ ] No other company's trademark in my name, subtitle or keywords
```
