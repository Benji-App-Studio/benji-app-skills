# Templates: Paid ads that pay for themselves

## Paid ads that pay for themselves

#### Creative-testing tracker (Template)

```
CREATIVE TESTING TRACKER (one row per ad)

Ad name: [app] | [TEST or SCALE] | [format] | [angle] | v[NN] | [date]
  example: TRAIL | TEST | ugc-maya | pain | v01 | 2026-06-01
Concept in one line:
Angle: PAIN / PROOF / AUTH / DEMO / OTHER
Format: UGC / static / native text / app demo / other
Avatar and awareness level:
Hook (opening line or headline):
New concept, or variation of which ad?
Launch date and ad set:

RESULTS (update daily)
Spend: $     CPM: $     CTR: %     Hook rate: %
Installs:    CPI: $     Trials/purchases:     CPA: $
Baseline CPA: $     Trial-to-paid (once old enough): %
Early ROAS:

DECISION: kill / keep testing / winner -> variations / winner -> scale
Why, in one line:
What this teaches the next batch:
```

#### First-test plan (Template)

```
FIRST PAID TEST PLAN

App:                 Channel: Meta (Facebook + Instagram)
Start date:          Decision date (about 1 month in):
Budget: $500, or what I can lose without hurting the business

MY NUMBERS
Install-to-paid rate: ___%    Average first payment: $___
Break-even CPI (rate x first payment, after the store fee): $___
Target CPA (trial or purchase): $___

TRACKING
[ ] Meta SDK events verified: install / trial start / purchase
[ ] ATT prompt live
[ ] MMP connected and collecting (not optimizing yet)
[ ] Revenue source of truth: ___

SETUP
ABO testing campaign, broad audience
Optimization event: ___
Destination: App Store custom product page
1-2 ad sets, one per angle, 3-5 ads each
Daily budget per ad set: $20-50, or 2-3x target CPA if affordable
5 genuinely different concepts:
1.
2.
3.
4.
5.

RULES (decided before launch)
Per ad: kill when CPA is clearly worse than baseline after real spend;
potential winner when it beats baseline after real spend.
Whole test: early ROAS above 0.70 -> keep going and improve the funnel.
Below 0.70 after a month -> stop; fix conversion or move on.
No on-off switching, no big daily edits, no extra days for losers.
```

#### Kill-or-scale rules (Template)

```
KILL-OR-SCALE RULES
Judge after real spend (about 2-3 target CPAs), never after a set number of days.
Baseline = your account's normal CPA.

PER AD (testing)
- Real spend, no conversions -> kill (park it in the zombie campaign)
- CPA clearly worse than baseline -> kill (zombie campaign)
- CPA near baseline, strong CTR or hook rate -> keep testing; try a new hook
- CPA better than baseline -> winner: make variations, duplicate into scaling
- Winner fading (CPA up, CTR down, frequency up) -> new hook or opening;
  launch replacements now

PER WINNING AD SET (scaling)
- CPA steady since the last raise -> raise budget about 20%, wait 48 hours
- CPA jumps right after a raise -> let it settle before reacting
- CPA settles too high at the new level -> stop raising; add more winners beside it

WHOLE APP (first month)
- Early ROAS above 0.70 -> keep going and keep improving the funnel
- Below 0.70 after a month -> stop; fix conversion or move to the next app
- On track for $1.30 back per $1 within your payback window -> scale steadily
```

#### Daily and weekly ads checklist (Checklist)

```
DAILY
[ ] Spend pacing to plan; nothing stuck or overspending
[ ] Rejected ads and account warnings fixed
[ ] Ads with real spend: CPA checked against baseline
[ ] Clear losers parked in the zombie campaign; potential winners noted
[ ] Scaling ad sets raised about 20% only if CPA held for 48 hours
[ ] No decisions made on one bad (or great) day

WEEKLY
[ ] Ad spend vs revenue from my source of truth (MER, new-customer ROAS)
[ ] Trial-to-paid checked for cohorts old enough to judge
[ ] Paywall rate and paywall conversion still on target
[ ] Top spenders checked for fatigue: CPM, CTR, hook rate, frequency
[ ] Next batch launched: new concepts plus variations of winners
[ ] Backup ads topped up
[ ] Brand and non-brand search results reported separately
[ ] One line written: what this week's tests taught me
```

#### Weekly ads review prompt (Prompt)

```
You are my paid ads analyst for a subscription app. Below is last week's ad
export and my revenue from my subscription dashboard.

My numbers: target CPA $[ ], baseline CPA $[ ], break-even CPI $[ ].
Early ROAS goal: above 0.70. Long-term goal: $1.30 back per $1.
Ad names follow [app] | [TEST or SCALE] | [format] | [angle] | v[NN] | [date].

1. For each ad that has spent at least 2-3 target CPAs, label it KILL,
   KEEP TESTING, WINNER or FATIGUING, with one line of reasoning.
2. Group results by angle and format. Which carries the spend?
3. Walk the funnel (CTR, CPC, CPI/CPA, trial-to-paid, ROAS) and name the
   first weak step.
4. Flag gaps between platform revenue and dashboard revenue.
5. Suggest the next batch: new concepts plus variations of winners.

Say when there isn't enough data to decide, and separate correlation from
causation. Never suggest raising a budget more than about 20% at once.

[PASTE DATA HERE]
```
