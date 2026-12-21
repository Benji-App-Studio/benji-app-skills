# Paid ads that pay for themselves: Run your first test

## Run your first test

### The $500 go/no-go test
For each new app, @maubaron's team ships, hires 3–5 UGC creators and spends $500 on ads. ROAS above 0.70: keep spending and improving the product. Not there after a month: move to the next app. They're fine losing money at 0.70 in the first weeks.

ROAS (return on ad spend) is revenue divided by ad spend, so 0.70 means each $1 has returned $0.70 so far. Early ROAS undercounts subscriptions, because renewals keep arriving after you paid for the click. The longer-term bar comes from @aureliuscajigas: $1 of spend that eventually returns $1.30. Write your kill rule down before launch, so you can't quietly move the goalposts.

### Set up the test
- **One ABO campaign.** In ABO (ad set budget optimization) you set each ad set's budget, so every test gets a fair share. In CBO (campaign budget optimization, which Meta now calls Advantage+ campaign budget) Meta splits one budget across ad sets; keep that for scaling. Meta now sets up app campaigns as Advantage+ app campaigns by default, so check the budget setting before you launch a test.
  *Ads Manager › campaign › Budget strategy: choose Ad set budget (ABO), not Campaign budget (Advantage+ campaign budget). Screenshot: Adapty's documentation*
- **Ad sets by angle.** @aureliuscajigas puts about 5 ads in each ad set, with $20–50 a day behind it. [@benradack](https://x.com/benradack/status/2104206209167266158) gives each angle its own ad set holding 3–4 ads, budgeted at 2–3× his average CPA a day so it can win a couple of purchases daily. On $500, that means 1–2 ad sets.
- **Broad audience,** your verified optimization event, and the App Store (ideally a custom product page) as the destination.

### Judge ads on spend, not time
Don't kill an ad just because a set number of days has passed. In the same 3 days, one ad can spend $100 and another $10. Compare each ad's CPA (cost per acquisition: the price of each action you optimize for, like a trial or purchase) with your account's normal level. CTR (click-through rate), CPC (cost per click), hook rate (the share who watch past the opening) and CPM matter less, but they show where an ad fails.
- **CPA better than baseline after real spend:** potential winner.
- **CPA clearly worse after real spend:** kill it.
- **Real spend:** a workable definition is about the cost of 2–3 conversions at your target CPA.

@aureliuscajigas says the urge to give a mediocre ad 2 more days has cost him far too much money; when you feel it, you already know. Don't worry if Meta barely spends on 1 or 2 of your 5 ads, either. Minimum spend controls can force it, but usually let Meta back its picks: you need the best ads found, not every ad tested.

### Budgets and learning
Platforms learn from steady data. Switching campaigns on and off, big budget jumps and constant edits confuse them; @maubaron says scaling too fast once wrecked his team's TikTok optimization. Expect early costs to be higher than later ones, as Rise's fall from a $4 to a $0.8 CPI shows.

**First-test plan**
```text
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
