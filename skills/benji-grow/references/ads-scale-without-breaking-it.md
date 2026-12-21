# Paid ads that pay for themselves: Scale without breaking it

## Scale without breaking it

### Keep raising while it pays
Scaling too slowly is a mistake too. Alex Slater says he kept his budget at a few thousand dollars a day for a long time while the ads were profitable. He "never fought to scale" and his revenue stayed at the same level. His rule: while ROAS is 1.01x or better, keep raising the budget, because subscribers who renew later add profit on top. He says ROAS seldom drops that low before spend reaches millions a month, that 1.6x–2x is common in his experience, and that most big apps spend $30M–50M a year on paid ads.

Two cautions before you copy him. His numbers sit well above the $1.30-per-$1 long-term bar earlier in this guide, so treat them as one founder's results, not a target. And he doesn't say whether his ROAS counts revenue before or after Apple's cut. If your dashboard counts it before, 1.0x still loses money, so scale against your own break-even ROAS (see Do the math). He gives no pace either; use the steps below.

### Vertical scaling: more budget on a winner
@aureliuscajigas raises a winning ad set about 20% every 48 hours while it holds: $500 a day becomes $600, then you wait, then raise again if it still works. CPA wobbles after each raise because Meta must find new people, so judge where it settles once you stop. [@antonioventre_](https://x.com/antonioventre_/status/2053541334166737216) calls 10–20% every few days the standard on Meta, and @maubaron scales TikTok 15–20% a week.

### Horizontal scaling: more winners side by side
Eventually every raise pushes CPA too high. Instead of forcing 1 ad set from $1,000 to $2,000 a day, run 2 winners at $1,000 each. The cheapest extra $500 a day is often a new ad, not more squeezed from the old one. Strong accounts do both, with a steady flow of new tests feeding the scaling campaign.

### Bid caps (advanced)
Once you trust your numbers, set a CBO budget far above what you expect to spend, and give each ad set a bid cap (a ceiling on Meta's bid) equal to your maximum CPA: customer value ÷ target ROAS. A $60 order at a 3x target means a $20 cap. Not spending? Raise the cap 10–15%. Spending above target CPA? Lower it 10–15%. Aim for at least half the budget spent with ROAS on target. @antonioventre_ reports an $18 cap taking a campaign from $70 to $2,000 a day at 4x ROAS, with no budget changes. A subscription app first needs a customer value it trusts ([the numbers guide](../../benji-numbers/references/numbers-overview.md)).

### Creative fatigue
Winners wear out as more of the audience has seen them: CPA rises, CTR falls, frequency (average views per person) climbs and spend stalls. @zackpaid automates alerts at CPM up 20% week over week, CTR down 15%, hook rate under 25% or frequency over 3.0, and keeps at least 10 approved backup ads ready. Refresh the hook, opening, font or colour first, and keep replacements testing while winners still work. Testing must grow with spend, too: an ad that holds at $100 a day may break at $1,000. Alex Slater names fatigue as one reason ROAS often slips a little as budgets rise: more spend shows the same ads to the same people until they get annoyed. His answer is to keep testing different angles, not only fresher versions of the same ad.

### When you're stuck
@nicktheriot_'s agency, which reports $8.4M of client spend in 30 days, runs a fixed checklist and fixes only the first failure. Adapted for apps:
1. Are you testing new, varied ads every week?
2. Have you tested where people land (store page or web funnel)? One new landing page cut a client's cost per acquisition by $20, almost half.
3. Have you tested the offer itself, not just discounts: how sure people are it works, the result, the effort, the speed?
4. Do customers stay? Ads can't fix churn (people cancelling).
5. Only then try new formats, awareness levels, avatars and products.

### Your daily and weekly routine
Paid ads reward boring repetition: @aureliuscajigas says the business gets built on dull days, making the next ad after a string of failures.

**Daily and weekly ads checklist**
```checklist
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

### Let AI do the legwork
[@yasser_elsaid_](https://x.com/yasser_elsaid_/status/2083499100176064633) tells founders to connect their ad accounts to Claude or Codex through APIs, so one request pulls a pulse report from every platform. @zackpaid uses Meta's MCP (a connector that lets an AI assistant read a tool's data) instead: his agent checks every 15 minutes, flags tired ads and pauses losers itself. Their warnings: AI confuses correlation with causation and jumps to conclusions (@yasser_elsaid_), and automation multiplies a good strategy without fixing a broken one (@zackpaid). Let it enforce guardrails; make the big calls yourself.

**Weekly ads review prompt**
```prompt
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
