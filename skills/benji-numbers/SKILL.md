---
name: benji-numbers
description: Reads an app's numbers and says what to fix - the three funnel ratios, unit economics (LTV, CAC, payback, ROAS), which step leaks, a weekly 30-minute review, and whether to kill, keep or scale the app. Also sets up Mixpanel events. Use when the user has a live app and shares downloads, revenue, conversion, retention or ad numbers, asks why it isn't making money, wants analytics set up, or wants a weekly review.
---

# Read the numbers

Turn a pile of figures into one thing to fix this week.

The benji skill (`../benji`) has the calculators and keeps the plan. Save each step with `../benji/scripts/project.py` if the user has a project.

Paths and commands here are relative to this skill's folder. Run scripts by their full path, from the user's app folder.

## Get the numbers

Ask for the last 28 days: views, installs, people who reached the paywall, people who paid, revenue after the store fee, ad spend. Take what they have and mark the rest **unknown**: a missing number is a finding, and often the first thing to fix. If they have Benji App OS connected, read it there.

Ask too: is the paywall hard or soft, is there a trial, how long is the onboarding, and how many hours a week do they have? The answer depends on it.

Check three things before trusting a ratio: the same dates for every number, installs that really came from those views, and enough people (under about 100 installs, say it's too early and what to do meanwhile).

## Work it out

```bash
python3 ../benji/scripts/calc.py ratios views=… installs=… reachedPaywall=… paid=…
python3 ../benji/scripts/calc.py money price=… billingPeriod=year cpi=… installsThatPayPercent=… renewalRatePercent=…
```

`cpi` is ad spend divided by installs **from ads**. Dividing by all installs hides a losing ad. No ads, or no figure? Leave the money verdict out.

When the calculator says CAREFUL, its verdict rests on a default: get the real number or present it as an example. Never pass it on as advice.

## Find the leak

Go down in order and stop at the first step below target. Fixing a later one first is wasted work. The targets are in [the three ratios](references/rule-three-ratios.md).

| Step | Target | If it's low, fix |
|---|---|---|
| Views to installs | about 5 per 1,000 views | the message: hook, demo, store page (`benji-grow`, `benji-launch`) |
| Installs to paywall | 75% | onboarding (`benji-money`) |
| Paywall to paid | 10% | plans, price, paywall (`benji-money`) |
| All installs to paid | about 10% hard paywall, 2% soft ([source](../benji-money/references/rule-hard-paywall-no-trial.md)) | the paywall type before its wording |
| Paid to staying | see [benchmarks](references/numbers-benchmarks-and-numbers.md) | the product and its reason to return (`benji-build`) |

First make sure the leak is real: install the app fresh and see whether the paywall shows every time.

Then name **one** fix: what to change, which number should move, by how much, and the date you'll look again.

## Every week

30 minutes, same time (`s5-weekly-review`). Fill the sheet in [templates-numbers](references/templates-numbers.md), compare with last week's (`project.py history s5-weekly-review`), name the first broken step, judge every running ad (`calc.py adjudge`), choose one main bet. Save it, so next week starts from it.

## The big decision

[Kill, keep or scale](references/rule-kill-keep-scale-app.md) and [unit economics](references/rule-unit-economics.md) decide whether the app deserves more money. Say "stop" when the rule says stop. A closed app that taught something beats six more months of hoping.

## Set up measuring

No events yet? Agree the short list in the build spec, then follow [skill-mixpanel-events](references/skill-mixpanel-events.md): a few events that answer decisions, no personal data in them, checked one at a time. Afterwards update the App Privacy answers and the privacy manifest.

You help read the numbers of the user's own business. You aren't their accountant, tax or investment adviser.

Everything else is in the [index](references/INDEX.md).
