# Paid ads that pay for themselves: Set up Meta and tracking

## Set up Meta and tracking

### How Meta picks who sees your ad
Whenever someone scrolls Facebook or Instagram, Meta runs a split-second auction for that slot. The top bid doesn't simply win: Meta predicts how likely each person is to take each advertiser's chosen action, and how valuable it would be. It's a prediction engine that learns from results, not a targeting tool you aim.

So the event you optimize for decides what it learns. Ask for installs and it finds people who install. Ask for purchases and it finds people who pay. A cheap, shallow event can buy you lots of users who never pay.

Alex Slater explains the loop with subscription start as the event. Meta looks at what each new subscriber watches in their feed, such as self-improvement or faith videos, shows your ad to more people with similar habits, and learns again from whoever converts. A bigger budget only runs that loop faster.

### Choose your optimization event
- **Hard paywall, no trial:** optimize for the purchase or subscription.
- **Free trial:** you can optimize for trial starts, but judge ads on trial-to-paid.
- **Keep trials short while testing.** With a 7-day trial you're paying Meta now and won't know for a week whether those users were worth it. @jakecastilloooo would prove people pay up front before adding any trial, and reports that 84% of people who cancel a 3-day trial do it within its first 2 days (55% on day 0, per RevenueCat).

### Set up tracking in this order
1. **Meta SDK.** An SDK (software development kit) is code inside your app; Meta's version reports installs and in-app events. Set up install, trial start and purchase, and run your first campaigns on them.
2. **Verify.** Make a test purchase and confirm every event lands in Meta's Events Manager.
3. **ATT.** Apple's App Tracking Transparency prompt asks iOS users whether your app may track them across other companies' apps and sites; tracking without it isn't allowed. When people decline, ad networks rely on Apple's SKAdNetwork and its successor, AdAttributionKit, which report ad installs only in aggregate and with a delay. Meta adds its own Aggregated Event Measurement, but its iOS numbers will still be incomplete.
4. **MMP alongside.** An MMP (mobile measurement partner) credits installs and purchases to the ads and channels behind them. Connect it now so it builds history while your SDK campaigns run.
5. **Switch late.** Move to MMP-optimized campaigns only after the MMP has logged plenty of conversions. Switch early and Meta learns from a near-empty dataset. The SDK gets you moving; the MMP gives you better data later.
6. **One revenue number you trust.** Cal AI sent ads to App Store custom product pages (extra versions of your store page, each with its own link and data) and estimated ad revenue as their revenue × 1.3, says co-founder [@zach_yadegari](https://x.com/zach_yadegari/status/2058230278313648293), because many people see an ad, then install by searching the store.

**Which MMP?** Indie founder [@ivesparrowai](https://x.com/ivesparrowai/status/2079872821862285510)'s 2026 comparison: AppsFlyer, the market leader, gives 12K free conversions or 1 year, whichever ends first, then $0.07 each; Adjust is much cheaper but contract-only; Tenjin is free for 2K conversions a month, then $0.04 each or a $200-a-month plan ([AppsFlyer](https://www.appsflyer.com/pricing/) and [Tenjin](https://tenjin.com/pricing) pricing, Nov 2026); AppMetrica lacks Meta integration. Check current prices.

### Warm up a new ad account
A fresh account has no history. [@aureliuscajigas](https://x.com/aureliuscajigas/status/2088304647014641893), who scaled 2 apps to around $20K a month each, first runs a small engagement campaign for 3–5 days, with harmless images people like reacting to (he uses puppies or babies), then switches to conversion ads. Meta shows no public reputation score, and a warm-up won't save a bad app or ad; the goal is a calm start. Dumping money into weak conversion ads, flicking campaigns on and off and making big daily edits send messy signals. That raises the risk of rejected ads, higher CPMs (cost per 1,000 impressions), throttled delivery and, over time, restrictions.
