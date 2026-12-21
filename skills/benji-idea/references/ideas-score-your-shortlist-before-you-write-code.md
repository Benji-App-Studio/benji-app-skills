# Find an app idea people already pay for: Score your shortlist before you write code

## Score your shortlist before you write code

Take your top 5 to 10 ideas, spend about 10 minutes on each with the 6 checks below, then fill in the scorecard. Cross ideas out freely: a crossed-out idea costs nothing; a built one costs weeks.

### Check 1: what's left to sell after the entry feature?

Name the entry feature: the thing that gets someone to install. Then name what they'd still want, and pay for, once they have it. If the free part delivers all the value, nothing is left to sell, and freemium (a free core with paid extras) can't work. You'd need a hard paywall (pay or start a trial before using the app) or a different split. @marclou claims under 3% of free users ever end up paying, one reason he argues for dropping free plans entirely. (Paywall design is [the paywalls guide](../../benji-money/references/paywalls-overview.md).)

> **Example:** Piano lessons from TikTok clips. Entry feature: turn one clip into a short lesson. Still to sell: a full plan at the user's level, more songs, progress tracking. That gap lets a free first lesson lead into the paywall. Now take an app that gives one AI pose suggestion for a photo. If one suggestion is all anyone needs, nothing is left to sell: charge before the first result, or give people a reason to use it every week.

Then look for a free giant. Alex Slater warns that some ideas fail however good the app is, because a huge free option already does the job: an AI translator behind a paywall is up against Google Translate. If a free app covers the core job, yours needs something the free one can't do.

### Check 2: does the billing match how the app gets used?

Every pricing model carries a hidden assumption about usage. Find it before you copy a competitor's model.

| Model | What it assumes | Seen in practice |
|---|---|---|
| Weekly plan | An urgent or short-lived need, and an easy first yes | @seraleev pairs weekly (easy to try) with yearly (best value) |
| Yearly plan | People stay for months | Flame reportedly went from 0.8% retention in version 1 to 50% day-30 retention after adding a daily question, a morning reminder, streaks and widgets (per @WasimShips) |
| One-time price | One big moment | The $79 medical-school interview prep app |
| Free trial | The value shows up fast | @seraleev uses a 3-day trial |
| Hard paywall | The promise alone is worth paying for | FaceKit reportedly sells annual and weekly plans with no free trial (per @stat_biz) |

Day-30 retention is the share of new users still active 30 days after they install.

The disagreement on subscriptions: @marclou, a builder of 35 web startups, avoids them and claims a one-off price is 10x easier to sell, while @seraleev dropped lifetime deals altogether to grow subscription revenue. Both can be right. A subscription is fair, and keeps paying, only when value keeps arriving. If your idea's value is one-and-done, find the recurring problem inside it or charge once.

Before you have data, @chhddavid suggests starting at $4.99/week and $29.99/year. Don't debate cents yet.

### Check 3: can you name the one channel?

Write down where your first users will come from. One channel, not a list.

- **Does your audience live there?** [@rsalimx](https://x.com/rsalimx/status/2055646368551637249), who has studied how businesses win customers with TikTok slideshows, has a rule: TikTok content sells when your customers already spend time on TikTok and Instagram. Selling to businesses? X, LinkedIn or YouTube fit better. Don't force a channel your buyers don't use, and run the creator-density search described earlier.
- **Master one first.** @seraleev and @jakecastilloooo agree: get one channel working and add a second only after the first plateaus. @seraleev grows mainly with Google Ads; @jakecastilloooo built a large creator program at Cal AI. [@kedytcom](https://x.com/kedytcom/status/2084220399147962744), who has shipped 25+ apps, adds that his earners won on distribution, not on better code.
- **Organic alone may not pay.** Organic means users you get without paying for ads. @carlmonkft now advises using organic posting only to learn the platform and your niche, get the first 500 to 1,000 downloads, and collect data.

### Check 4: does your price clear the paid floor?

Paid ads are the channel you can always buy more of, so check the math even if you plan to grow without them.

- @jakecastilloooo's rule of thumb: Meta rarely gets you a customer for under $30. If your annual plan is $30, paid ads at best break even.
- His Cal AI principles put it more bluntly: paying $20 to win a customer worth $5 isn't a business; it's a way to burn cash.
- A workable channel, per @aureliuscajigas: each $1 of ad spend eventually brings back about $1.30.
- The formula: CPA (cost per acquisition: what one paying customer costs you in ads) = cost per click ÷ conversion rate (the share of clickers who end up paying).

> **Example:** Your plan is $29.99 a year. In Apple's Small Business Program, Apple keeps 15%, so you receive about $25.49. Against a $30 acquisition cost, each paid annual subscriber loses you about $4.51 in year one. A $4.99 weekly plan nets about $4.24 a week after the same cut, so that subscriber has to pay for 8 weeks before covering $30. Your options: charge more, choose an audience that pays more, make renewals likely, or lean on a cheaper channel and treat paid as a bonus.

### Check 5: can you show it in 5 seconds?

For many consumer apps, discovery now happens in short video: someone sees a clip, gets the problem, downloads and tries the app, all on one phone within minutes. So the idea has to read on screen almost instantly.

- **Write the first 5 seconds.** Describe the opening shot, the action and the result. If it only makes sense with narration, it's weak for social.
- **Find the transformation frame.** [@screenshotfirst](https://x.com/screenshotfirst/status/2077528835663315243), reviewing an art app's screenshots, suggests one frame with the input on one side and the result on the other: a run in, an artwork out. The same works for a plate in, calories out.
- **Put the product inside the content.** In one campaign @roman_khaves describes, AI-written pickup lines landed mid-conversation over basketball clips, and viewers wanted to know where the lines came from. The app was the punchline. When your app's output entertains on its own, the content sells it.
- **Look for the moment people ask about.** @noahxops points to Cal AI, Cluely and Alarmy as apps whose core moment did the selling. If viewers would comment asking which app that is, you have one.

### Check 6: can you ship it fast with the team you have?

- **Scope.** Can the core loop, a paywall and basic analytics be built in about a week? If it needs months, licenses or hardware, it isn't a first bet.
- **Team.** @jakecastilloooo ranks what matters in a teammate: available first, able to learn second, experienced last.
- **Co-founders.** @carlmonkft says skip a co-founder on a first app, since you'd be splitting very little money. @jakecastilloooo, at far bigger scale, argues for generous equity so people build like owners. Both fit their stage: start lean, and share ownership once there's something worth owning.
- **Speed.** The fastest iterator tends to win; @jakecastilloooo calls speed the only moat left.

### The idea scorecard

**Idea scorecard (one copy per idea)**
```text
IDEA: ______________________   DATE: __________
Pitch in under 10 words: ______________________
Loop in one sentence: ______________________
Shape: tracker / coach / simple utility
Proof app (name, price, chart spot): ______________________

Score each line 0, 1 or 2.

1. Someone already pays for this ............ [ ]
   0 = nothing similar earns money
   1 = nearby apps earn, or people pay for non-app fixes
   2 = an app in the niche makes $100K+/month or holds a top chart spot

2. The audience already spends .............. [ ]
   0 = students, builders, people who'd make it themselves
   1 = mixed
   2 = they buy gear, services or apps for this, or face a high-stakes moment

3. Evidence you collected ................... [ ]
   0 = only your hunch
   1 = a handful of comments
   2 = 5+ different people, in their own words, in 2+ places

4. A reason to come back tomorrow ........... [ ]
   0 = one-and-done
   1 = weekly at best
   2 = a natural daily or near-daily loop

5. Something left to sell ................... [ ]
   0 = the entry feature is the whole value
   1 = a small gap
   2 = a clear next thing people will want and pay for

6. Billing matches usage .................... [ ]
   0 = a subscription on a one-off need
   1 = not sure yet
   2 = recurring value for a subscription, or a one-time price for a one-time moment

7. One named channel ........................ [ ]
   0 = no plan beyond hoping it spreads
   1 = a channel, but your buyers aren't really there
   2 = your buyers live there and many different creators cover the niche

8. Paid math ................................ [ ]
   0 = first-year revenue per payer, after Apple's cut, is under about $30
   1 = close to it
   2 = clearly above it, or a free channel already works for you

9. Shows in 5 seconds ....................... [ ]
   0 = needs explaining
   1 = clear with a caption
   2 = an obvious before/after, or a moment that makes viewers ask which app it is

10. Ship in about a week .................... [ ]
   0 = months, licenses or hardware
   1 = 2 to 4 weeks
   2 = core loop and paywall in about a week

TOTAL: ___ / 20
Knockouts: a 0 on line 1 or line 7 parks the idea, whatever the total.
16-20 = run cheap tests this week
11-15 = fix the weakest line or sharpen the angle, then re-score
0-10  = park it

Biggest risk: ______________________
Cheapest way to test that risk: ______________________
```
