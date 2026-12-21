# Know your numbers and run it like a business: Track the right things from day one

## Track the right things from day one

You can't do any of this without clean data. Set it up before you spend, not after.

### The funnel, step by step

Track each step as a count and as a rate from the step before:

1. **Views:** people who saw your content or ad.
2. **Installs:** view-to-install is installs per 1,000 views.
3. **Onboarding finished.**
4. **Paywall viewed:** paywall rate is the share of installs that see it.
5. **Trial started or purchase made:** trial start rate.
6. **Trial converted:** trial-to-paid, counted only once the trial has ended.
7. **Paid:** install-to-paid (also called download-to-paid) is the share of installs that ever pay.
8. **Renewed, cancelled or refunded:** churn and refund rate by plan.
9. **Revenue:** gross, net, MRR, and **ARR** (annual recurring revenue, roughly MRR × 12).
10. **Spend:** by channel, with CPI, CAC, ROAS and payback.

[@carlmonkft](https://x.com/carlmonkft/status/2103429573098492004), who lost 2 years on an app that failed, lists 3 to watch from the start: download-to-paid, trial start rate and how often the paywall gets shown. Your subscription tool (such as RevenueCat or Superwall) and App Store Connect cover most of this list.

### Cohorts beat totals

A **cohort** is a group of users who installed in the same week, or came from the same channel. Follow each one over time: how many paid by week 1, 4 and 12, and how much net revenue each install has produced. Totals blend old and new users and hide change. Cohorts show whether this week's users are better or worse than last month's.

- **Let cohorts mature.** If users start a free trial, their paid conversion means little until the trial ends.
- **Find the payback week.** Put each cohort's cumulative net revenue per install next to the CPI you paid for it. The week the first number passes the second is your payback point.

> **Example:** One day's cohort, from Alex Slater's travel app (reported). A single day brought 2.7K signups, and about 2 weeks later that cohort had produced $120 in revenue. Suppose, as in his own example, the creator video behind those signups cost $1,000: on paper the deal is about $900 down. He keeps buying that traffic because travelers come back to book again, so he expects the cohort to keep earning for months, perhaps to $1.5K. That's a payback bet, not a result. Make it only once older cohorts have actually passed what you paid for them, and cap the spend until they do.

### Attribution: know what you can't see

Attribution means matching a purchase to the ad or post that caused it. On iOS it's never perfect.

- **SKAdNetwork** (Apple's privacy-safe ad attribution, now joined by its successor AdAttributionKit) reports in aggregate, and @jakecastilloooo notes the data arrives about 48 hours late.
- An **MMP** (mobile measurement partner) links ad clicks to installs and purchases. In a 2026 comparison by [@ivesparrowai](https://x.com/ivesparrowai/status/2079872821862285510), an indie founder, AppsFlyer was the market leader with pay-as-you-go pricing, Adjust was much cheaper with similar features but contract-only, and Tenjin was a low-cost option with limited features (prices are in the benchmarks table).
- **Custom product pages** are App Store page versions with their own links, so you can see revenue by ad. Cal AI cofounder [@zach_yadegari](https://x.com/zach_yadegari/status/2058230278313648293) multiplied that revenue by 1.3, because many people who saw an ad downloaded straight from the store instead of through the link.
- **Web-to-app funnels** send people from the ad to a web page before the install, and tools like FunnelFox build them. That gets back attribution, captures emails and lets you A/B test (show 2 versions to split traffic).
- **Channel charts** work even when attribution is fuzzy. Put each channel's views and your daily signups on one chart. Alex Slater's PostHog dashboard shows his SideShift campaign views and his app's signups rising and falling together, so he backs SideShift, while Instagram brings views without many signups. A shared spike is a clue, not proof: confirm it with a test, such as pausing the channel for a week, before you move big money.
- **Creator programs** get harder to attribute as they grow. Log every post, compare total spend with total revenue, and don't let fuzzy attribution stop you from asking whether the program pays for itself. Alex Slater runs that check on every creator, UGC and YouTube deal before he decides whether to renew it and whether to scale that channel and style.

### Check before you celebrate

[@rossark0](https://x.com/rossark0/status/2057516201975197984) posted that his hard paywall (no free use without paying or starting a trial) converted at 80%+. He soon corrected it: a tracking error, and the real rate was about 6.5%. Still good, just not magic. Before you act on any big jump, count the actual purchases in App Store Connect or your subscription tool.

### Daily glance, weekly decisions

- **Daily:** a quick look at spend, installs, new payers, revenue and CPI. You're looking for something broken, not a trend. @aureliuscajigas says most day-to-day swings are plain variance, so zoom out before you react.
- **Weekly:** the full dashboard, cohorts and decisions, in your weekly review.
- **Monthly:** profit and loss, cash, taxes, and a ranking of your apps.

Some founders fill in their tracking sheet by hand, on purpose, because typing each number forces them to look at it.

**Weekly metrics dashboard**
```text
WEEKLY DASHBOARD
App: ________   Week of: ________
For each line: this week / last week / 4-week average / target

ACQUISITION
- Spend by channel (ads, creators, agencies, tools):
- Views (content + ads):
- Installs (paid / organic):
- Installs per 1,000 views (target about 5):
- Cost per install, paid only:

FUNNEL
- Onboarding finished (% of installs):
- Paywall viewed (% of installs, target 75%+):
- Trial started (% of paywall views):
- Paid (% of paywall views, target 10%+):
- Trial-to-paid (only trials that ended this week):
- Install-to-paid (% of installs that paid):

MONEY
- Gross revenue:
- Net revenue (after store fee, refunds, tax, commissions):
- New MRR / lost MRR / total MRR:
- Refunds (count and $):
- Paid CAC (paid spend ÷ new payers from paid):
- Blended CAC (all spend ÷ all new payers):
- MER (total revenue ÷ total marketing spend):
- ROAS on net revenue, day 7 and day 30:

RETENTION (latest cohorts old enough to judge)
- Day-7 and day-30 active (% of cohort):
- Weekly-plan churn / annual renewal rate:
- Payback week (cumulative net revenue per install > CPI):

CONTENT
- Posts published / creators active:
- Best post (views, installs, payers):
- Net revenue per 1,000 views:

CASH
- Cash in bank / payouts due in the next 30 days:
- Spend already committed for the next 30 days:
- Tax set aside this week:

NOTES
- What changed this week (releases, prices, campaigns):
- Anything too good or too bad to be true? Raw data checked? (y/n)
```

### Let an agent assemble it, then you decide

[@yasser_elsaid_](https://x.com/yasser_elsaid_/status/2083499100176064633) connects his ad accounts, CRM (customer database) and outreach tools to an AI coding agent such as Claude through their APIs, one folder per tool in a single repo. One request then pulls everything and reports what's working and what needs fixing. His warning matters: these models miss variables they can't see, confuse correlation with causation, and jump to conclusions. Let the agent gather and summarize. You make the calls.

The same agents can build single-purpose charts for you. Alex Slater asks a coding agent such as Codex or Claude Code for a chart linked to his live data, for example the revenue that each day's signups went on to bring in. That one chart answers the cohort question above.

**Weekly pulse prompt**
```prompt
You are the analyst for my app [name]. Attached: the last 8 weeks of exports from [ad platforms], [subscription tool], [App Store Connect] and my content log.

1. Fill in this weekly dashboard for each week: [paste template].
2. Flag any metric outside its range over the previous 4 weeks, and say when a sample is too small to trust.
3. Compare my funnel with these targets: about 5 installs per 1,000 views, 75% reaching the paywall, 10% of those paying. Name the first step that falls short.
4. Calculate paid CAC, blended CAC, MER, day-7 ROAS on net revenue and each mature cohort's payback week. Show your math.
5. Suggest up to 3 tests for the weakest step, each with a hypothesis, spend limit, judge date and kill result.

Rules: no cause and effect from timing alone. Say what data would confirm it. Write "unknown" instead of guessing.
```
