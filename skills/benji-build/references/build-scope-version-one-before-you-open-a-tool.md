# Build your app fast with AI: Scope version one before you open a tool

## Scope version one before you open a tool
Code is cheap now. [@chhddavid](https://x.com/chhddavid/status/2103052210904989770), who builds with the AI app builder Shipper, claims a focused consumer app can go from idea to usable in a day. So the costly mistakes are about what you build, not how. Speed also changes the odds. [@aureliuscajigas](https://x.com/aureliuscajigas/status/2088304647014641893), who reports 2 apps at around $20K a month each, argues that if you can try 10 ideas while someone else tries 1, you don't need better predictions. You need one hit.

### Write your loop as a single sentence
The core loop is the action a user repeats and the reward they get each time: trigger, action, reward, reason to return.

> **Example:** A plant-care app. The plant droops, you snap a photo, you get a one-line fix and a watering reminder, and you come back when it fires. If your loop needs 2 sentences, the app is too big.

Then answer 5 questions:
1. **Promise:** why download it? One outcome, in the user's words.
2. **5-second test:** can a stranger tell what it does in 5 seconds? [@jakecastilloooo](https://x.com/jakecastilloooo/status/2072667908040224839), the operator behind Cal AI, says that if people have to think about it, you've lost them.
3. **First win:** what do they get in the first session? @chhddavid aims for real value within about 30 seconds of onboarding.
4. **Reason to return tomorrow:** a streak, reminder, widget, plan or new content. This is the one founders forget.
5. **Paid part:** what sits behind the paywall, the screen that asks for money? Strategy is [the paywalls guide](../../benji-money/references/paywalls-overview.md).

> **Example:** [@WasimShips](https://x.com/WasimShips/status/2076630369470730567), retelling a breakdown by Anne from the couples app Flame, says it launched with 0.8% retention, since nothing brought people back. A daily question, a morning reminder, a streak shared with your partner and home-screen widgets took it to a reported 50% day-30 retention (the share still using it a month later). The fix was a reason to return, not a better paywall.

### What's in, what's out
In version one: the core loop working end to end, onboarding that reaches the first win, a paywall wired to real products, analytics events (plus ad attribution if you'll run ads) and crash reporting. @aureliuscajigas lists nearly the same for his one-week MVP (minimum viable product, the smallest version that proves demand). @jakecastilloooo is stricter about order: paywall first, then onboarding, then features, and he says in-app polish waited until revenue reached the millions.

Out of version one: social features, achievements, themes, long settings screens, an AI chat bolted on for show, admin panels, Android (add it once the idea earns it), and accounts if the data can live on the phone. Accounts bring obligations, such as in-app account deletion and a demo login for App Review.

The test for any feature: does it make the loop work, reach the first win, or collect money or data? If not, it goes on the later list. Growing an app once people care is easy. Shrinking one with 30 features is painful.

> **Example:** Alex Slater says he built his first app, QUITTR, in about 10 days, and that it has since passed 2 million downloads. His rule for version one: "just build the core feature." QUITTR launched with only that; a community, a content blocker and smaller extras came later. A friend of his building a rival to the screen-time app Opal went the other way, spending days, maybe weeks, making notifications fire reliably, a detail Slater says nobody would notice.

### Borrow patterns, not pixels
Use 5 to 10 apps built around the same behavior. Screenshot first launch, onboarding, home, the core action, empty states, permission prompts, the paywall and settings, and save them in a `references` folder your AI can read. Copy decisions (how many steps, when they ask for notifications, how fast you see a result), never branding, code or artwork. Mobbin, a searchable library of real app screens, is a quick place to find them. Alex Slater pulled a Snapchat camera screen from it to show his agent what he wanted, and credits his attached reference screenshots for how much of his first onboarding came out right. Visual direction is [the design guide](../../benji-plan/references/design-overview.md).

### Set a deadline that scares you
Give yourself about a week to reach a first TestFlight build of the loop. @jakecastilloooo recommends deliberately unreasonable deadlines, because missing an aggressive one still leaves you quick.

**Version one brief**
```text
APP: [name]            FOR: [one specific person]
PROMISE: [one outcome, in their words]
CORE LOOP: [trigger] -> [action] -> [reward] -> [reason to return]
FIRST WIN: [what they get in session one, and how fast]
REASON TO RETURN TOMORROW: [streak / reminder / widget / plan / new content]
WHAT THEY PAY FOR: [the part behind the paywall]
IN VERSION ONE: [list]
LATER, AND WHY: [list]
REFERENCE APPS (screens in /references): [list]
FIRST TESTFLIGHT BUILD BY: [date]
```
