# Paid ads that pay for themselves: Beyond Meta: TikTok, Apple Ads, Google and web-to-app

## Beyond Meta: TikTok, Apple Ads, Google and web-to-app

### TikTok Spark Ads
@maubaron reports his team's app growing from $3K to $25K a month with Spark Ads. Their rules: build a content machine first (they started with UGC reactions plus an app demo); push lots of posts as Spark Ads (they once boosted only posts above 10K views, and now let the algorithm choose); start at $50+ a day and scale 15–20% a week. On a small budget, boosting only posts that already did well organically, as Pep AI does, is the safer start. Push everything once volume and budget allow.

### Apple Ads
Apple Ads puts your app at the top of App Store search results for keywords you bid on. You pay per tap (CPT), and the taps come from people already searching for what you do. @Cedric_Roberge started Pep AI's search ads at about $40 a day. [@Hartdrawss](https://x.com/Hartdrawss/status/2073731188477325758)'s $500 plan:
1. **Ceiling.** Keep CPI below a user's value: if a user brings you $5 in 30 days, pay at most $5 an install. The guide puts CPT on low-competition keywords at $0.50–1.50.
2. **Keywords.** The exact names of your 5 biggest competitors, terms for the job your app does (calorie counter, not health app), and long-tail searches (specific, low volume) with fewer than 10 apps bidding. Sensor Tower shows who bids.
3. **Setup.** A Search Results campaign with exact match only (the ad shows for that exact term), $20 a day for 7 days ($140).
   *Apple Ads › Create Campaign: Ad Placement = Search Results, then your countries and daily budget. Screenshot: Apple Ads Help*
4. **Read.** A conversion rate (installs ÷ taps) above 15% means the keyword fits. After 7 days, drop keywords under 10% with CPI above user value, and double the budget on the rest.
5. **Scale.** Take your top 5 keywords to $50 a day, add broad match on them (related searches too), and test a separate Search tab campaign (shown before people search; Apple sets placement per campaign): cheaper, lower intent.
6. **Maintain.** Check in every 3 days during the first 2 weeks, since rivals' bids can turn a keyword cold. Trim bids $0.10 at a time until clicks drop.
   *Apple Ads › Keywords: select keywords › Edit Max CPT Bid and lower them by amount ($0.10 at a time). Screenshot: Apple Ads Help*
7. **ASO.** After 30 days, put your best keywords into your keyword field, subtitle and description (ASO is App Store optimization; see [the App Store guide](../../benji-launch/references/app-store-overview.md)).

Your own name? @jakecastilloooo says keep it simple, your name plus the terms you want; @Hartdrawss says skip your name, since you rank for it anyway. If you bid on it, use a separate campaign and don't count those installs as growth.

### Google Ads
Google can carry an app on its own: it's @seraleev's main channel. These tips come from @lifemaximised's Google Search explainer, so check how they map to app campaigns. With no conversion data, bid with Maximize Clicks or Manual CPC; once you have 15+ conversions over the past 30 days, switch to Maximize Conversions; add a CPA or ROAS target only when results are steady. Set target ROAS too high and Google chases the cheapest wins: people who already know your brand. Add your brand as a negative keyword in prospecting campaigns, and read the search terms report weekly for waste.

### Web-to-app funnels
A web-to-app (web2app) funnel sends ad traffic to your website, usually a quiz-style onboarding, where people pay (for example through Stripe, which also captures their email), then download the app and log in. On the web, Meta's pixel and server-side events do the SDK's job.

**Why.** @jakecastilloooo says you keep roughly 95% of revenue, though many small developers already pay Apple only 15%, so the gain can be smaller than 30% comparisons suggest. You can test prices Apple wouldn't allow. @simonecanciello says you're paid right away instead of after 45+ days, points to an app doing $2M+ a month with a 30+ page funnel, and says it suits language, habit and calorie apps. @jakecastilloooo adds that Glam AI reportedly reached $70M ARR this way.

**Trade-offs.** Fewer people finish a web checkout, though those who do pay more, says [@frederickjames](https://x.com/frederickjames/status/2114347402819690646), who works with apps making $5K–$150K a month. @zach_yadegari says ads straight to the app, measured with custom product pages and an MMP, worked best for Cal AI; other routes lost too much attribution. You also take on payments, account linking and refunds. Payment rules outside the App Store vary by country and change often: show subscription and auto-renew terms clearly, make cancelling easy, and get advice first.

Test pages like ads: [@blvckledge](https://x.com/blvckledge/status/2109630434426696102)'s agency tested 100+ article pages, each matched to its own ad, and reports taking a client from $0 to about $280K a month in spend in 5 months. Also, from July 2026 App Store links stopped opening from Instagram DMs and bios, and from TikTok on iOS (paid ads were unaffected; it may since be fixed), per [@MaxHirsch13](https://x.com/MaxHirsch13/status/2083555148693917911) and [Apple's developer forums](https://developer.apple.com/forums/thread/840249). He links to a site that redirects instead. Practical order: first test to the App Store, web2app once you have winners.
