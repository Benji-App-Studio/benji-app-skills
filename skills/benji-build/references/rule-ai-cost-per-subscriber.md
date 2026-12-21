# Rule: do the AI margin math before you build an AI feature

From the guide ["Build your app fast with AI"](build-overview.md), section "AI features and what they cost you".

## The rule

> "Every AI call costs money, so plan it like a feature."

> "Margin per subscriber = what you keep from the price − their AI cost − your share of free users' AI cost − what you paid to acquire them."

## The method (from the AI cost calculator)

- AI cost per subscriber = cost per use × uses per active day × active days.
- Free users' cost = free users per subscriber × free uses each × cost per use.
- Net per month = price × (1 − store fee), spread over the months in the billing period.
- Uses a day that would eat all of it = (net − free users' cost) ÷ (cost per use × active days).

See the calculator: `calc.py aicost` for the interactive version.

## Worked example from the guides

A $29.99 yearly plan, after Apple's Small Business Program takes 15%, leaves about $25.49. Meta ads rarely bring in a customer for under $30 (see the document rule-paid-floor), so you're about $4.51 behind in year one before a single AI call, and cash lags too. Every AI request widens the gap unless renewals, organic installs or a higher price close it.

## Where the model runs

| Where | Cost per use | Verdict |
|---|---|---|
| On the phone (on-device models) | No API bill | Short text tasks, private data, offline use |
| Your server calling a model API | Per token, image or second of video | Anything that needs a strong model; needs a backend, rate limits and spending caps |
| The app calling the API with your key | Nothing until the key leaks | Never: anyone can extract the key and run up your bill |

## Levers that keep costs sane

1. **Keys on the server, limits everywhere.** Rate-limit every AI endpoint and set a hard spending cap with every provider.
2. **Count free uses on the server,** where a reinstall can't reset them.
3. **Use the smallest model that passes your tests, and re-check often.**
4. **Cache repeated answers and trim prompts.**
5. **Move simple work onto the phone** where the hardware allows.
6. **Keep it narrow.** AI apps that worked each solved one tight problem.
7. **Know which model you're running,** its cost per use and where the key lives.

## When to apply it

Before you add any AI feature, and again whenever you change the model, the free allowance or the price. Fill in the worksheet: cost per use, uses per active user per day, active days, free uses, net price per subscriber per month (after the 15% or 30% store fee), AI cost as a % of net, a per-user daily cap and a provider spending cap.
