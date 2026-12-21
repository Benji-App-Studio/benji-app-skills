# Know your numbers and run it like a business: Do the money math first

## Do the money math first

Consumer apps are a hard business, and [@signulll](https://x.com/signulll/status/2066559568491225283) sums up why. You bid against every other advertiser for the same attention, so rivals set your costs. Users can leave in one tap. And people pay small amounts, on emotion: a $2 price rise or a shift in mood can trigger a cancellation. That's why a handful of numbers matter more than any feature you ship this month.

Everything here comes back to one test. Does a paying customer bring in more money than they cost to win, fast enough that you don't run out of cash first?

### What you keep from each sale

The price on your paywall is not what you earn. Before the money lands, these come off:

- **Store fee.** Apple keeps 30% in most countries, or 15% in its [Small Business Program](https://developer.apple.com/app-store/small-business-program/) for smaller developers, and everyone pays 15% on a subscription once the subscriber has paid for a year. The EU (26% from 1 Oct 2026, 15% for small businesses) and Japan (21% + 5% since Dec 2025) have their own rates. The lower rate isn't automatic: you have to apply. [Alex Slater](https://www.youtube.com/watch?v=FvY8RZHTwTU&t=18740s), whose first app passed 2 million downloads, points out that developers with no more than $1M a year in proceeds qualify, brand-new ones included. Check the current terms where you sell.
- **Tax.** In many countries the price includes VAT or sales tax, and that comes off first.
- **Refunds.** Some buyers get their money back.
- **Commissions and payout fees.** [@Cedric_Roberge](https://x.com/Cedric_Roberge/status/2057176722999845338)'s peptide-tracking app, Pep AI, pays creators 15% of the subscription sales made with their personal codes (reported). [@ereniroh](https://x.com/ereniroh/status/2055385348021141969) pays RevenueCat, his subscription platform, a 2.5% fee to receive about 80% of his App Store revenue early. RevenueCat's [Early Payouts](https://www.revenuecat.com/early-payouts) arrive the next business day, need a US company and are still in beta.
- **Variable costs.** AI model calls, servers, and measurement tools that bill per conversion.

What's left is your **net revenue**. Apple calls it proceeds. Use net for every number below.

### CAC: what one paying customer costs

**CAC** (customer acquisition cost) is what you spent to win customers in a period, divided by the new paying customers you got. Count ads, creator fees, agency fees and tools.

- **CPI** (cost per install) is spend divided by installs. Cheap installs mean little if few people pay. CAC is CPI divided by your install-to-paid rate. With example numbers: a $2 CPI and 5% of installs paying means each payer costs $40.
- **Paid vs blended CAC.** Blended CAC divides all spend by all new payers, including people who found you for free. It makes paid channels look cheaper than they are. Track paid CAC on its own. Then track **MER** (marketing efficiency ratio: all revenue ÷ all marketing spend, every channel combined) to see whether the whole business is growing. [@lifemaximised](https://x.com/lifemaximised/status/2111000099731968397), an ads specialist, reports seeing accounts that showed a 5x return overall but only about 1.6x on genuinely new customers.
- **Your channel's floor.** [@jakecastilloooo](https://x.com/jakecastilloooo/status/2100251866261057762), who ran marketing at Cal AI, says Meta rarely brings in a customer for under $30. With an annual plan near $30, paid ads can at best break even.
- **Your time.** He also points out that a creator who gets 30,000 views a post takes as much managing as one who gets 500,000.

### LTV: what one paying customer is worth

**LTV** (lifetime value) is the total net revenue a paying customer brings in before they cancel. The simple version: net revenue per billing period, times the average number of periods a payer stays. If the same share of payers cancels every period, the average stay is about 1 divided by that share. With example numbers: if 25% cancel each month, the average payer pays about 4 times.

- **Weekly plans** build LTV a little at a time, and **churn** (the share of payers who cancel in a period) shows up within weeks.
- **Annual plans** collect a year up front, but you won't know your renewal rate for 12 months.
- **Early on, you don't know your LTV.** Treat early spend as a capped learning budget. A guess in a spreadsheet doesn't show you can afford more spend.

For a reality check, look at revenue per user. [@vahebagdasar](https://x.com/vahebagdasar/status/2081138329391931452)'s paywall-testing team pooled numbers across 10 health and fitness apps, each above $500K in **MRR** (monthly recurring revenue), and found $2.23 to $2.89 of revenue per user by day 90, depending on the trial setup. Even big apps make a few dollars per user in their first 90 days. If your CPI is far above that, you're betting on renewals.

### Payback period

**Payback period** is how long a group of new customers takes to bring in as much net revenue as you spent to win them. It sets how fast you can grow, because you pay for ads and creators now and the store pays you later. Before you commit spend, decide how many months you can afford to wait for the money to come back.

### ROAS and break-even ROAS

**ROAS** (return on ad spend) is revenue divided by ad spend. A ROAS of 1.3 means $1.30 back for every $1.

- Always say which revenue (gross or net) and over what window (day 0, day 7, day 30). Subscription revenue keeps arriving, so ROAS rises over time.
- **Break-even ROAS** is 1 divided by your margin, the share of revenue you keep. Keep 85% after a 15% store fee and you break even at about 1.18 on gross revenue. At a 30% fee it's about 1.43. A ROAS of 1.0 on gross revenue loses money.
- Early ROAS below 1 can be fine if renewals will carry the cohort later. [Logan Milano](https://x.com/benjiianc/status/2113022671994737142), the mad-honey drink founder I interviewed, scaled paid ads at 0.5 ROAS alongside subscriptions. What matters is the long-run number: [@aureliuscajigas](https://x.com/aureliuscajigas/status/2088304647014641893), who grew 2 apps to about $20K a month each (reported), treats $1 that eventually returns $1.30 as something you can build on. Alex Slater says he'd make that trade every time.

### 2 worked examples

> **Example:** Break-even cost per install, from [@desmondhth](https://x.com/desmondhth/status/1959925977447845956)'s reported numbers for his app, Rise. Organic traffic had shown him that about 10% of installs paid, and the average purchase was $20. So each install was worth $2, and $2 was his break-even CPI. His first $3,000 test month came in at a $4 CPI. Instead of quitting, he listed what he hadn't worked on yet: onboarding he hadn't improved in a while, a higher price he hadn't tested, average creatives, and a budget too small for the ad system to learn from. After 3 months, his average CPI was $0.80. One refinement: that $2 is before the store's cut. After a 15% fee, break-even sits closer to $1.70.

> **Example:** One month for a made-up app. All inputs are example numbers except the funnel rates, which are the Cal AI targets: 75% of installs reach the paywall and 10% of those pay.
> - You spend $3,000 on ads at a $2 CPI: 1,500 installs.
> - 7.5% of installs pay, so you get 112 new payers.
> - Each pays $29.99 for a year. With 5% refunds and a 15% store fee, you keep $24.22 per payer.
> - CAC is $3,000 ÷ 112 = $26.79.
> - Gross revenue is $3,359, so day-0 ROAS looks like 1.12. But break-even ROAS here is 1 ÷ (0.95 × 0.85) = 1.24. In net terms you got back $2,712, about 90% of your spend.
> - If 30% renew after a year, 2-year LTV is $24.22 + (0.3 × $24.22) = $31.49. LTV ÷ CAC is about 1.2, and payback only arrives with the renewals, a little over a year out.
> - Verdict: thin. Cut CPI, lift install-to-paid, add a weekly plan or raise the price. A $1.50 CPI alone would bring CAC down to $20, and the first charge would pay it back.

The same math turns views into dollars. At the target rates (5 installs per 1,000 views, 7.5% of installs paying) and $24.22 net per payer, 1,000 views are worth about $9 in first-year net revenue. A creator deal that works out to a $5 **CPM** (cost per 1,000 views) pays back within the year at those rates. Anything above about $9 doesn't. And views include repeat viewers, not just new people.

**LTV and payback calculator**
```text
LTV AND PAYBACK CALCULATOR
Copy into a sheet. One row per line. Mark every input you guessed.

| Line | What it is / formula in words                              | Yours |
|------|------------------------------------------------------------|-------|
| A    | Price per billing period (week, month or year)              |       |
| B    | Store fee % (30% in most countries; 15% in the Small        |       |
|      | Business Program and after a subscriber's first year)       |       |
| C    | Refund % (refunded sales ÷ all sales, last 90 days)         |       |
| D    | Other % taken from revenue (affiliates, payout fees,        |       |
|      | tax if your price includes it)                              |       |
| E    | Variable cost per payer per period (AI calls, servers,      |       |
|      | per-conversion measurement fees)                            |       |
| F    | Net per period = A x (1 - B) x (1 - C) x (1 - D) - E        |       |
| G    | Periods a payer stays = 1 ÷ churn per period                |       |
|      | (replace with your cohort data once you have it)            |       |
| H    | LTV = F x G                                                 |       |
| I    | Acquisition spend in the period (ads, creators, agencies)   |       |
| J    | New payers from that spend                                  |       |
| K    | CAC = I ÷ J                                                 |       |
| L    | LTV ÷ CAC = H ÷ K (must stay above 1 after all costs)       |       |
| M    | Payback = paid periods until cumulative net revenue per     |       |
|      | payer passes K (quick estimate: K ÷ F), plus the store's    |       |
|      | payout delay (up to about 2.5 months on the App Store)      |       |
| N    | Break-even ROAS on gross = A ÷ F (price ÷ what you keep)    |       |
| O    | Break-even CPI = install-to-paid % x F (first period only)  |       |
| P    | Net revenue per 1,000 views = installs per 1,000 views      |       |
|      | x install-to-paid % x F                                     |       |
```
