---
name: benji-grow
description: Gets users for an app with free short videos (TikTok, Reels, Shorts), creators and small Meta ad tests, using Benji's rules for hooks, creator deals, test budgets and when to kill or scale. Use when the user wants downloads, asks what to post, needs video hooks or scripts, wants to hire or pay UGC creators, plans or judges ads, or asks whether to scale or stop an ad.
---

# Get users

The benji skill (`../benji`) has the calculators and keeps the plan. Save each step with `../benji/scripts/project.py` if the user has a project.

Paths and commands here are relative to this skill's folder. Run scripts by their full path, from the user's app folder.

## Which channel, in this order

1. **Free short videos first.** They cost time, not money, and teach which message works.
2. **Creators** once a video format has worked at least once.
3. **Ads** once strangers already pay: about 75% of installs reach the paywall and about 1 in 10 of those pay. Below that, ads only make the loss faster. Fix the funnel in `benji-numbers`.

## Free videos

- Read [the short version](references/content-overview.md), then plan two weeks: accounts, formats, hooks, posts a day.
- Write hooks and scripts yourself from the user's app and audience, using [templates-content](references/templates-content.md). Give ten to pick from, not one.
- Judge a video with `python3 ../benji/scripts/calc.py post`. Downloads count, views don't. Weekly: [content review rule](references/rule-content-weekly-review.md).

## Creators

- Work out the ceiling before talking money: `calc.py creator` with the app's own conversion, which breaks even at the ceiling, so offer less, with the [deal maths](references/rule-creator-deal-maths.md).
- Find, brief and pay: [templates-creators](references/templates-creators.md) and the [program kit](references/templates-creator-program-kit.md). [Kill and keep rule](references/rule-creator-kill-keep.md).
- You draft the messages. The user sends them. Agreements, usage rights and paid-partnership labels are part of every deal.

## Ads

- **Before spending:** [are you ready](references/ads-are-you-ready-for-paid-ads.md), tracking set up, and a total the user can afford to lose.
- **Plan:** `calc.py adtest`, with [the first $500 rule](references/rule-first-ad-test-500.md) and the [Meta playbook](references/playbook-meta-ads.md).
- **Make them different on purpose:** one ad per level of the [awareness ladder](references/playbook-awareness-ladder.md), in the right [sizes](references/playbook-meta-creative-specs.md). Small variations of one idea count as one ad.
- **Judge:** `calc.py adjudge`, with [judge and scale](references/rule-judge-and-scale-ads.md). After real spend, never after a number of days. No normal cost per purchase yet? Use the most a customer may cost, `ltv` from `calc.py money`. One ad with one sale isn't a test: say so.

You prepare campaigns; nothing goes live or spends without the user's clear yes, and new ads are created paused.

## Rules for every video and ad

- It shows what the app really does. No invented results, reviews, doctors or before-and-after pictures.
- Copy a format that works, never someone's footage, face, name or music without the right to use it.
- Health, money and beauty claims need proof and careful words. Meta rejects ads that point at the viewer's own condition.
- One clear thing to do at the end.

Everything else is in the [index](references/INDEX.md). Next: `benji-numbers`, every week.
