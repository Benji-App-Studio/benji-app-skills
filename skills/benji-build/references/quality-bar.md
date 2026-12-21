# The quality bar

Check each screen as it's finished, then walk the whole app before launch. Anything that fails gets fixed or cut. Nothing ships as "good enough for now".

## Every screen

- [ ] One thing on the screen matters most, and it's obvious which.
- [ ] Nothing touches an edge or another element. Side margins are the same on every screen.
- [ ] Everything tappable is at least 44 × 44 points and reacts to the press.
- [ ] The main button stays in the same place from screen to screen.
- [ ] Empty: one line on what goes here and one button to start. Loading: the layout doesn't jump. Error: what happened, in plain words, and what to do.
- [ ] Largest text size: nothing overlaps or is cut off. Long names and big numbers fit.
- [ ] Dark mode is designed, not inverted. Text is readable in both.
- [ ] VoiceOver reads every icon-only button and every chart as something useful.
- [ ] Smallest and largest iPhone both look intended.

## Movement and touch

- [ ] Movement answers something the user did, then settles. No bounce, no loops, no rows flying in one by one.
- [ ] Reduce Motion turns movement into simple fades.
- [ ] Haptics on commits only: saved, finished, selected. Never on scroll.
- [ ] The first win has a moment of its own.

`rule-motion-house-rules.md` in `benji-plan` has the timings.

## Words

- [ ] Short, plain and specific to this audience. No "unlock", "supercharge" or exclamation marks everywhere.
- [ ] No placeholder text, no "coming soon", no other app's name.
- [ ] Every claim is true today. No invented reviews, user counts or countdowns that reset.

## The first two minutes

- [ ] Someone new can say what the app does from the first screen.
- [ ] Every onboarding answer is used later, and the user can see that it was.
- [ ] Permissions are asked for when they're needed, after a line on why. Saying no still leaves a working app.
- [ ] The paywall shows the price, the period, what renews and how to cancel, with Restore, Terms and Privacy.

## The walk-through

From a fresh install, writing down every hesitation:

1. Onboarding, once answering everything and once going back and changing answers.
2. Paywall: buy, cancel, restore. On a soft paywall, close it and use the free version until it stops you.
3. The core action, five times in a row, fast.
4. Delete something. Undo it, or be warned first.
5. Close the app in the middle of the core action and reopen it. Nothing is lost.
6. Aeroplane mode, and again on slow data if the app uses a network.
7. Change the phone's date to tomorrow, and to next month: streaks, reminders and trials still make sense.
8. Every settings row does what it says, including deleting all data.
9. A notification arrives, and tapping it lands in the right place.
10. Largest text size and dark mode, start to finish.

Fix the worst three things, then walk it again. Stop when a full walk finds nothing you'd be embarrassed by.
