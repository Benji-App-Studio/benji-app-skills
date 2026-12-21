# Onboarding, paywalls, pricing and retention: Set prices you can defend

## Set prices you can defend

### Plans
Weekly plus yearly is the most common pairing here; @seraleev calls weekly the easy try and yearly the best value. FaceKit, an appearance-improvement app, pairs annual with weekly, pushes the annual and has no trial, according to a teardown by [@stat_biz](https://x.com/stat_biz/status/2107166428088656040). QUITTR paired monthly with yearly: $14.99 a month or $44.99 a year at launch, Alex Slater says, with the yearly later tested down to $29.99. Keep to 2 or 3 options, with the annual as your anchor (the reference price the others are judged against), because each extra plan makes people hesitate. Use a fixed order, longest to shortest or the reverse. Pre-select the plan you want most people on: [@alexpagepilot](https://x.com/alexpagepilot/status/2081003282550706303), an e-commerce operator, claims 60–80% of buyers keep whatever is pre-selected.

### Starting prices
With no data, don't agonize over $27.99 versus $31.99 a year. [@chhddavid](https://x.com/chhddavid/status/2103052210904989770)'s guide to building apps that earn $10K+ a month suggests opening at $4.99 a week and $29.99 a year. Early on, *when* you ask for money matters more than the number. Later, test the prices of competitors who are clearly winning; @terencepli counts that among Emma's biggest wins. Just don't treat a famous app's price as the answer. Alex Slater warns that Cal AI charging $29.99 a year says nothing about what your app should charge. Once traffic comes in, he tests every plan type (weekly, monthly, yearly) and prices far apart, such as $20, $30, $49 and $100 a year, and keeps whatever earns the most per download.

### Anchor honestly
$52 a year feels like a decision. About $1 a week doesn't. Show the annual as a weekly cost, but make the amount actually billed, and how often, the clearest price on the screen, with the per-week figure beside it in smaller type.

Your user's own timeline can be an anchor too. QUITTR's last screens promised a quit date 90 days away, then offered $14.99 a month or $44.99 a year. Three months of the monthly plan comes to about $45, the price of a full year, so the annual looked like the safe choice, especially to anyone afraid of a relapse. Slater says the 90 days also kept the goal realistic. If you borrow this, base the date on the user's answers and a pace real users reach.

### How high?
- **Price for mindshare.** Cal AI deliberately undercharged, @jakecastilloooo says. At a low price, trying the app takes no thought, trying turns into habit, and habit makes it the default pick. Thin margins can be fixed later. Being ignored can't.
- **Price to the outcome.** @marclou says charge more than rivals, since the second-cheapest option rarely gets talked about. @WasimShips says high-stakes, emotional problems (dating replies, appearance, interview prep) carry higher prices. He reports that a $79 one-time medical-school interview app converted better than a $9.99-a-month study app.

Consumers also leave over increases; the commentator [@signulll](https://x.com/signulll/status/2066559568491225283) notes they often churn (cancel) over a $2 rise. Raise prices for new users first, add value when you do, and read Apple's rules on raising prices for existing subscribers. **To settle it:** price to the outcome and the alternatives, then check that price against your cost to win a customer. In a crowded category against famous apps, a lower price can help you get picked. Then let a test pick the winner.

> **Example:** Alex Slater's math for 1,000 downloads. 100 buyers at $30 a year bring in $3,000. 50 buyers at $100 a year bring in $5,000. Half the conversion, about 67% more money. That's why a price test is scored on ARPU, not on conversion.

### Check the price against what a customer costs
[The numbers guide](../../benji-numbers/references/numbers-overview.md) covers unit economics. Here you need one check. On Meta it's hard to get your CAC (customer acquisition cost: what you spend to win one paying customer) under $30, @jakecastilloooo warns, and for many apps $30 is the whole annual price, so paid ads break even at best in year one. You also pay for ads now and collect later. Founders such as [@simonecanciello](https://x.com/simonecanciello/status/2082154366803312796) mention waiting 45+ days for Apple payouts; [@ereniroh](https://x.com/ereniroh/status/2055385348021141969) says RevenueCat pays him about 80% of his Apple revenue early, for a 2.5% fee. RevenueCat's [Early Payouts](https://www.revenuecat.com/early-payouts) arrive the next business day, need a US company and are still in beta.

> **Example:** [@desmondhth](https://x.com/desmondhth/status/1959925977447845956), Rise's founder, knew about 10% of installs paid, with a $20 average purchase, so each install was worth about $2. That was his break-even CPI (cost per install) before the store fee. His first ads came in at $4 per install. He listed a stale onboarding, untested higher prices and weak creatives as fixable, and reports a $0.8 average CPI 3 months later.

### Per country, and no lifetime deals
Set prices by local purchasing power: a $10 plan in the US might be $4 in the Philippines, says [@frederickjames](https://x.com/frederickjames/status/2114347402819690646), who works with app founders earning $5K to $150K a month. It matters most when organic videos bring in users from everywhere. App Store Connect lets you price each country separately, and he suggests having an AI agent do it through the App Store Connect command-line tool. Skip lifetime deals. @jakecastilloooo cites legal headaches, trouble if you sell the company, and little gain over a well-priced annual plan.

### Web checkout
Some large apps send ad traffic to a web funnel first (web2app): people pay on a website through Stripe, then log into the app with the same email. You keep roughly 95% of revenue instead of giving Apple 30% in most countries (15% in its Small Business Program), you can test prices Apple wouldn't allow in the app, and you get paid sooner. @jakecastilloooo notes that Glam AI reportedly reached $70M ARR this way. Fewer people finish a web checkout, but those who do are worth more, says @frederickjames. FunnelFox is one tool for building these funnels.

Alex Slater saw that trade-off in a test on one of his apps. Through Apple, his $29.99-a-year plan converted 13% at an ARPU of about $2.88. Billing through Stripe, which takes around 3%, converted fewer people but nearly doubled ARPU. Sending buyers from inside an iOS app to your own checkout is exactly what Apple's payment rules govern. The rules on linking from your app to web payments vary by region and keep changing (in the US, linking out is allowed; in Aug 2026 Apple proposed a 15% fee on those sales, still pending), and on the web you handle refunds, sales tax and auto-renewal law yourself, so get the setup checked.

**Starter price sheet**
```text
STARTER PRICE SHEET
What the user gets, in their words: ____________________
Pain level: low / high
Usage this price assumes (daily habit? short burst?): ______
Competitor prices (weekly / monthly / yearly / trial): ______

My plans (2-3, fixed order):
- Yearly: $____ (pre-selected, labeled "best value")
- Weekly or monthly: $____
Line under yearly: "$____ per week" (smaller than the billed price)
Trial at launch: none / 3-day / 7-day
Later test: paid trial at $____ for ____ days
Exit offer if they back out of payment: $____ a year (no fake "one-time")
Price test: 3 yearly prices: $____ / $____ / $____
Lifetime deal: no

If buying ads: expected cost to win one payer (CAC): $____
Does a payer's first-year revenue cover it? yes / no
Local prices set for main countries: yes / no
Next price review: ______
```
