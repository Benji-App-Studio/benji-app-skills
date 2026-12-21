# Onboarding, paywalls, pricing and retention: Keep subscribers: retention and win-back

## Keep subscribers: retention and win-back

Churn means subscribers canceling or not renewing. You've already paid to win them, so keeping them is your cheapest growth.

Renewals are also where paid growth turns a profit. Alex Slater knows founders who only break even on ads in year one and count on next year's renewals for the profit. That bet needs people to stay, and retention is where he says QUITTR fell short: he thinks about 80% of yearly subscribers canceled at renewal. Part of that comes with any app that fixes a problem: the better it works, the sooner people stop needing it. He also estimates that about 35% of cancellations come in the first month and roughly 30% of those on day one, often from people canceling at once so they can't be charged later. Many come back and resubscribe if the app earns it.

### Win the first 24 hours
@rossark0 found that users of his alarm app who got its core win, a successful morning, within their first 24 hours retained 30x better and paid 8.6x more often. His method: find the one action that separates people who stay from everyone else, deliver it within 24 hours rather than a week, make it easy to succeed at, and let people write their reason down (his labeled alarms retain 2x). If the action is buried, your retention number only measures who was patient enough to dig for it.

### Loops, streaks and widgets
@chhddavid suggests stating your loop in one line. For a fitness app: get today's workout, do it, see progress, come back tomorrow. If it needs more than a sentence, simplify the app. Make progress loud: celebrate completions, mark day 7, and show an 18% improvement or $143 saved in big numbers.

According to @WasimShips, Flame went from 0.8% retention to 50% at day 30 with simple recurring value: a daily question, a morning reminder, a warning that you'll lose your streak and let your partner down, and home-screen widgets, which stay in view where notifications get ignored. Use streak warnings gently. Guilt costs more than it saves.

### Competition and friends
@rossark0 also calls a leaderboard his best retention decision: 58%+ of users joined from an optional tab, across 38+ countries, without any push. A daily or weekly competition gives new users a reason to return tomorrow and makes a fragile habit visible; keep it alive with notifications. Opal's invite-friends feature does the same for a private struggle.

### Give people something to lose
Alex Slater says the features that helped QUITTR's retention were streaks, a panic button to press when an urge hit, an AI coach, progress since day one shown the way a fitness band shows it, and above all a community. Members who had made friends and private chats there weren't going to give that up over $20 a year, and he believes the community saved tens of thousands of cancellations.

Memberships like DashPass and Uber One work the same way: being a member makes people use the service more, and the use keeps them paying. Once you have subscribers, the product itself matters again. For Menu IQ, the menu-scanning app he builds in the video, he'd add deeper personalization, badges for eating cleaner, a community and scan results better than any rival's.

### Notifications, support and renewal reminders
- Marketing pushes need opt-in and an in-app opt-out. Keep to about 1–2 a week, aimed at real moments: quitting onboarding, a trial ending, a streak at risk.
- Add in-app support so problems get fixed before people cancel; @frederickjames built a tool, Reception, for this. @seraleev says his retention method is simply reading feedback and shipping fixes often.
- For renewal reminders, @maxwellcopy tells people plainly a few days ahead (he uses 3) and leads with what they've achieved. His best performer frames the choice as upgrade or stay as you are, not stay or cancel.

### Cancellations and refunds
Apple runs the cancel flow for App Store subscriptions. You control:
1. a clear "Manage subscription" item in settings that opens Apple's page;
2. one optional question about why they're leaving;
3. one matching answer: support for a bug, a cheaper plan or one-time discount for price, reminder help for "not using it";
4. a one-tap exit. Never hide or block canceling.

Apple also has a retention API you can apply for; @frederickjames says there's good data it can cut churn by 20%. Apple handles App Store refunds: users ask Apple, and you can't refund them from your app. On a web checkout, refunds are yours. Clear prices and honest trial reminders mean fewer of them.

### Win-back
Trigger on events. Your subscription tool can flag a cancellation the moment it happens, and @frederickjames sends a tasteful discount off that webhook (an automatic message your server receives). Also reach people whose trial or subscription expired, and people who quit onboarding. Use Apple's offer types (promotional offers, offer codes, win-back offers) to discount for current or lapsed subscribers. Make one real offer, then stop.

**Win-back sequence**
```script
WIN-BACK SEQUENCE (iOS subscription app)
Rules: stop when they resubscribe. 1-2 marketing pushes a week max,
opted-in users only. Unsubscribe link in every email. One discount
per person. Deadlines only if real.

A. SUBSCRIPTION CANCELED (access continues until period end)
Next app open, in-app card: "Your plan stays active until [date].
  Mind telling us why you're leaving?"
  [Too expensive]   -> cheaper plan, or one-time [25-33]% offer
  [Not using it]    -> "Want a reminder at a time that suits you?"
  [Something broke] -> open support
Day 1, email: "Here's what you've done so far" + one unused feature.
  No discount yet.
3 days before access ends, push: "Your [streak/plan] pauses on
  [date]. Keep it going?"
Day access ends, email: "Come back for [X]% off your first
  [month/year]." Use an Apple promotional or win-back offer.

B. FREE TRIAL STARTED
Day 0: "Stuck? Here's how to [core action]." Most cancels come day one.
Day before it ends: "Your trial ends [date]. Then it's [price] per
  [period]. Manage or cancel any time in Settings."

C. LAPSED (expired, app still installed)
Day 7, push: "[Name], your [goal] plan is still saved."
Day 30, email: "What's new since you left" + offer, if still open.

D. ONBOARDING ABANDONED (notifications on)
Next day, push: "Your plan is almost ready. Pick up where you left off."

E. DELETE ATTEMPT (Home Screen quick action)
Label: "Before you go: [50]% off"
```
