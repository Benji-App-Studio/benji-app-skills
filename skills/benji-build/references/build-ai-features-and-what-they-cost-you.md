# Build your app fast with AI: AI features and what they cost you

## AI features and what they cost you
Every AI call costs money, so plan it like a feature.

| Where the model runs | Cost per use | Good for | Watch for |
|---|---|---|---|
| On the phone (Apple's Foundation Models, other on-device models) | no API bill | short text tasks, private data, offline use | Apple's models need a recent iPhone with Apple Intelligence; heavy work slows old phones |
| Your server calling a model API | per token, image or second of video | anything that needs a strong model | needs a backend, rate limits and spending caps |
| The app calling the API with your key | nothing until the key leaks | never | anyone can extract the key and run up your bill |

A token is a chunk of text a model reads or writes. Providers bill per token, so long prompts and long answers cost more. On-device AI is real today: [@ParkerOrtolani](https://x.com/ParkerOrtolani/status/2053283617556631786) made an iOS app with 8 small agents on Apple's Foundation Models using Codex, and @Jibran_05's 2025 Wrapped team analyzed camera rolls on the phone, which is also what strained older devices.

### Do the margin math first
Margin per subscriber = what you keep from the price − their AI cost − your share of free users' AI cost − what you paid to acquire them.

> **Example:** @chhddavid suggests $29.99 a year as a sensible first price. Apple's Small Business Program takes 15%, leaving about $25.49. @jakecastilloooo says Meta ads rarely bring in a customer for under $30, so a $30 annual plan at best breaks even on paid traffic. You're about $4.51 behind in year one before a single AI call, and cash lags too: you pay for ads today and collect over months. Every AI request widens the gap unless renewals, organic installs or a higher price close it.

**AI cost worksheet**
```text
FEATURE: [ ]   MODEL: [ ]   COST PER USE (provider dashboard): $[ ]
USES PER ACTIVE USER PER DAY: [ ] x ACTIVE DAYS PER MONTH: [ ] = MONTHLY AI COST PER USER: $[ ]
FREE USES ALLOWED: [ ] -> MONTHLY COST OF FREE USERS: $[ ]
NET PRICE PER SUBSCRIBER PER MONTH (after the 15% or 30% store fee): $[ ]
AI COST AS % OF NET: [ ]%   PER-USER DAILY CAP: [ ]   PROVIDER SPENDING CAP: $[ ] a month
CHEAPER FALLBACK: [smaller model / on-device / cached answer]
```

### Levers that keep costs sane
1. **Keys on the server, limits everywhere.** Rate-limit every AI endpoint (cap requests per user per minute) and set a hard spending cap with every provider, so a bug or an attacker can't drain your credits.
2. **Count free uses on the server,** where a reinstall can't reset them.
3. **Use the smallest model that passes your tests, and re-check often.** Anthropic said Opus 5.5 performs at the level of Claude Fable 5.1 for most tasks while costing 40% less to run than Opus 5. Fable 5.2, an optional update, came out on 9 Nov 2026. [@timmymckeegan](https://x.com/timmymckeegan/status/2090947295835549783) estimates most agent setups could be about 5x cheaper and faster with better model choice, configuration and distillation (training a smaller model to copy a bigger one).
4. **Cache repeated answers and trim prompts.**
5. **Move simple work onto the phone** where the hardware allows.
6. **Keep it narrow.** @WasimShips, who has built 30+ MVPs in a year, says his AI apps that worked each solved one tight problem with refined prompts, and the general ones failed. Narrow is also cheaper to run and easier to test.
7. **Know which model you're running.** Agents choose for you: Alex Slater suggested OpenAI's API for his menu scanner, and the finished app called Google's Gemini. Check the model, its cost per use and where the key lives.

### Test AI features like features
An eval is a repeatable test for an AI feature: fixed inputs, with a person, a script or another model grading the output. [@hamostaf04](https://x.com/hamostaf04/status/2083665857209917481), who helps companies with evals, warns that teams grade whether answers sound good, not whether they do the job. Save real inputs, weird ones included, and rerun them after every prompt or model change. Guard against prompt injection (user text that tries to override your instructions), and don't give the model unlimited power to call tools or query your database.
