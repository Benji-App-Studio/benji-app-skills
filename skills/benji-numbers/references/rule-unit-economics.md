# Rule: CAC, LTV, payback and break-even ROAS

From the guide ["Know your numbers and run it like a business"](numbers-overview.md), section "Do the money math first".

## The test everything comes back to

> "Does a paying customer bring in more money than they cost to win, fast enough that you don't run out of cash first?"

## The formulas

- **Net revenue (proceeds):** the paywall price minus store fee, tax, refunds, commissions and payout fees, and variable costs. Use net for every number.
- **Store fee:** Apple keeps 30% in most countries, or 15% in its Small Business Program (developers with no more than $1M a year in proceeds; you have to apply), and 15% on a subscription once the subscriber has paid for a year.
- **CAC** = spend in a period ÷ new paying customers. CAC = CPI ÷ install-to-paid rate. Example: a $2 CPI and 5% of installs paying means each payer costs $40. Track paid CAC separately from blended CAC.
- **LTV** = net revenue per billing period × average number of periods a payer stays. If 25% cancel each month, the average payer pays about 4 times.
- **Payback period:** how long a group of new customers takes to bring in as much net revenue as you spent to win them. Decide how many months you can afford to wait before you commit spend.
- **Break-even ROAS** = 1 ÷ your margin. Keep 85% after a 15% fee: about 1.18 on gross revenue. At a 30% fee: about 1.43. A ROAS of 1.0 on gross revenue loses money.
- **Break-even CPI** = share of installs that pay × net per charge (calculator method).

See the calculator: `calc.py money` for the interactive version.

## The thresholds

- **The long-run bar:** @aureliuscajigas treats $1 that eventually returns $1.30 as something you can build on.
- **The channel floor:** Meta rarely brings in a customer for under $30 (see the document rule-paid-floor).
- **Early ROAS below 1 can be fine** if renewals will carry the cohort later. Always say which revenue (gross or net) and over what window (day 0, 7, 30).
- **Reality check:** 10 big health and fitness apps made $2.23 to $2.89 of revenue per user by day 90. If your CPI is far above that, you're betting on renewals.

## Rules that come with it

- Early on you don't know your LTV: treat early spend as a capped learning budget.
- Annual plans hide churn for a year, so use day-7 and day-30 retention as the early warning.
- Fund spend from cash you have: you pay for ads now and the store pays you later.

## When to apply it

Before your first paid test, before every budget increase, and in the scale check of the document [rule-kill-keep-scale-app](rule-kill-keep-scale-app.md).
