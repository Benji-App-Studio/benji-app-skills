# Rule: judge ads on real spend, scale 20% every 48 hours

From the guide ["Paid ads that pay for themselves"](ads-overview.md), sections "Judge ads on spend, not time", "Decide: kill, iterate or scale" and "Scale without breaking it".

## The rule

> "Judge after real spend (about 2-3 target CPAs), never after a set number of days. Baseline = your account's normal CPA."

> "Don't kill an ad just because a set number of days has passed. In the same 3 days, one ad can spend $100 and another $10."

## Per ad (testing)

- Real spend, no conversions: kill (park it in the zombie campaign).
- CPA clearly worse than baseline: kill.
- CPA near baseline, strong CTR or hook rate: keep testing; try a new hook.
- CPA better than baseline: winner. Make variations, duplicate into scaling.
- Winner fading (CPA up, CTR down, frequency up): new hook or opening; launch replacements now.

## Per winning ad set (scaling)

- CPA steady since the last raise: raise budget about 20%, wait 48 hours.
- CPA jumps right after a raise: let it settle before reacting.
- CPA settles too high at the new level: stop raising; add more winners beside it (horizontal scaling).

@aureliuscajigas raises a winning ad set about 20% every 48 hours while it holds ($500 a day becomes $600). Others cite 10–20% every few days on Meta and 15–20% a week on TikTok.

## Whole app

- Early ROAS above 0.70: keep going and keep improving the funnel.
- Below 0.70 after a month: stop; fix conversion or move to the next app.
- On track for $1.30 back per $1 within your payback window: scale steadily.
- Alex Slater keeps raising while ROAS is 1.01x or better. The guide warns his numbers are one founder's results, and if your dashboard counts revenue before Apple's cut, 1.0x still loses money: scale against your own break-even ROAS.

## Fatigue alerts (@zackpaid)

CPM up 20% week over week, CTR down 15%, hook rate under 25%, or frequency over 3.0. Keep at least 10 approved backup ads ready.

## Bid caps (advanced)

Max CPA = customer value ÷ target ROAS. Not spending? Raise the cap 10–15%. Spending above target CPA? Lower it 10–15%.

## When to apply it

Every day you run ads. Don't give a mediocre ad 2 more days. See the calculator: `calc.py adjudge` for the interactive version.
