# Templates: Onboarding, paywalls, pricing and retention

## Onboarding, paywalls, pricing and retention

#### Starter price sheet (Template)

```
STARTER PRICE SHEET
What the user gets, in their words: ____________________
Pain level: low / high
Usage this price assumes (daily habit? short burst?): ______
Competitor prices (weekly / monthly / yearly / trial): ______

My plans (2-3, fixed order):
- Yearly: $____ (pre-selected, labeled "best value")
- Weekly or monthly: $____
Line under yearly: "$____ per week" (smaller than the billed price)
Trial at launch: none / 3-day / 7-day
Later test: paid trial at $____ for ____ days
Exit offer if they back out of payment: $____ a year (no fake "one-time")
Price test: 3 yearly prices: $____ / $____ / $____
Lifetime deal: no

If buying ads: expected cost to win one payer (CAC): $____
Does a payer's first-year revenue cover it? yes / no
Local prices set for main countries: yes / no
Next price review: ______
```

#### Onboarding rebuild prompt (Prompt)

```
Rebuild my app's onboarding.
Attached: (1) screenshots of my current onboarding, (2) screenshots of a reference onboarding whose structure I want to follow.
Follow the reference's order and pacing only. Don't copy its text, graphics or exact layout. Use my app's own colors, fonts and voice.
Screens, in order:
1. Welcome card: ______
2. Questions, one per screen, with options that cover every case: ______
3. A short loader that really builds the plan from the answers
4. Symptoms checklist: ______
5. What the problem costs (accurate facts, with sources): ______
6. The way out: benefits and what the app does: ______
7. Goals to pick: ______
8. Plan reveal with a realistic goal date based on the answers
9. Recap of their answers, then the paywall
Log an analytics event on every screen. When you're done, run the app and go through the whole flow to check that it works.
```

#### Onboarding script outline (Template)

```
ONBOARDING SCRIPT OUTLINE
App: ______   Pain level: low / high
Short flow (low pain): steps 1, 3, 4, 8, 14, 15
Long flow (high pain): all steps; every screen must earn its place

1. PROMISE: one outcome in the user's words: "____ without ____."
2. PROOF (optional): real ratings, awards or press only
3. DEMO: the magic moment in under 10 seconds (video or tappable)
4. GOAL: "What do you want to change?" Reuse it in the plan and paywall
5. CURRENT STATE: baseline numbers you will show back later
6. HABITS AND LIMITS: time available, routine, obstacles
7. THEIR REASON: "Why does this matter to you?" Save it, show it later
8. FIRST WIN: they use the core feature once (scan, lesson, result)
9. PAIN MIRROR (high pain only): symptoms, honest numbers on what the problem costs, then the way out
10. PERMISSIONS: explainer screen first, then the iOS prompt.
    If you'll send marketing notifications, say so and ask for opt-in.
11. EMAIL OR ACCOUNT (only if needed): "Save your plan so you keep it."
12. PLAN BUILD: short loader that really builds the plan from answers
13. PLAN REVEAL: their numbers, their timeline, their first step, a recap of their answers
14. PAYWALL: goal restated + 2-3 plans + trial timeline + "Cancel anytime"
15. AFTER PAYMENT: welcome, tomorrow's first action, reminder time

Track on every screen: viewed, completed, time spent, drop-off.
```

#### Paywall checklist (Checklist)

```
PAYWALL CHECKLIST
Offer
[ ] Headline states the outcome in the user's words
[ ] Uses what they told you: name, goal, numbers or plan
[ ] Before/after or timeline from their answers; every claim backed
[ ] 3-5 benefit lines at most
Plans and prices
[ ] 2-3 plans, always in the same order
[ ] The plan you want most people on is pre-selected and labeled
[ ] Billed amount and period are the most prominent price
[ ] Per-week figure is secondary and smaller
[ ] Prices set per country
[ ] Trial: length, price after, simple timeline
Trust
[ ] "Cancel anytime", and canceling really is easy
[ ] Only real ratings, reviews and press
[ ] Close button visible from the first second
[ ] Restore Purchases, Terms of Use and Privacy Policy links work
Flow
[ ] One main button, straight to Apple's payment sheet
[ ] At most one exit offer, never back to back
[ ] After payment: welcome screen and tomorrow's first action
Tracking
[ ] Events: viewed, plan picked, started, completed, canceled, closed
[ ] Variant and traffic source saved; numbers match App Store Connect
```

#### Paywall test plan (Template)

```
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

#### Win-back sequence (Script)

```
WIN-BACK SEQUENCE (iOS subscription app)
Rules: stop when they resubscribe. 1-2 marketing pushes a week max,
opted-in users only. Unsubscribe link in every email. One discount
per person. Deadlines only if real.

A. SUBSCRIPTION CANCELED (access continues until period end)
Next app open, in-app card: "Your plan stays active until [date].
  Mind telling us why you're leaving?"
  [Too expensive]   -> cheaper plan, or one-time [25-33]% offer
  [Not using it]    -> "Want a reminder at a time that suits you?"
  [Something broke] -> open support
Day 1, email: "Here's what you've done so far" + one unused feature.
  No discount yet.
3 days before access ends, push: "Your [streak/plan] pauses on
  [date]. Keep it going?"
Day access ends, email: "Come back for [X]% off your first
  [month/year]." Use an Apple promotional or win-back offer.

B. FREE TRIAL STARTED
Day 0: "Stuck? Here's how to [core action]." Most cancels come day one.
Day before it ends: "Your trial ends [date]. Then it's [price] per
  [period]. Manage or cancel any time in Settings."

C. LAPSED (expired, app still installed)
Day 7, push: "[Name], your [goal] plan is still saved."
Day 30, email: "What's new since you left" + offer, if still open.

D. ONBOARDING ABANDONED (notifications on)
Next day, push: "Your plan is almost ready. Pick up where you left off."

E. DELETE ATTEMPT (Home Screen quick action)
Label: "Before you go: [50]% off"
```

#### Paywall-closed follow-up (Script)

```
PAYWALL CLOSED, NO TRIAL OR PURCHASE
Starts: the paywall closes without a purchase · Stops: trial started, purchase, or opt-out

Day 0, in the app (the screen after the close):
"No problem. Your [goal] plan is saved. Start whenever you're ready." [See my plan]

Day 1, push (only if notifications are on):
"[Name], day 1 of your [goal] plan is ready. It takes [N] minutes."

Day 3, email (only if they gave an address and opted in):
Subject: Your [goal] plan, step 1
Body: one useful step from their plan, then a button: "Start your [N]-day free trial"

Day 7, one offer (once, and only if real):
"Get [plan] for [price] for your first year." [offer code / cheaper plan]

Rules: 1–2 marketing pushes a week at most. Unsubscribe link in every email. No fake deadlines.
Holdout: 10% of paywall closers get nothing. Compare revenue per install at day 14.
```
