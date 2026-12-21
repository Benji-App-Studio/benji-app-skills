# Onboarding, paywalls, pricing and retention: Build the paywall screen

## Build the paywall screen

### Where it goes
Put the main paywall right after the first result, plan or session, so people are keen to continue rather than wondering what they'd pay for. @terencepli also counts an early paywall, on Emma's second onboarding screen, among its biggest wins. Several paywalls in one onboarding is a gray area with Apple, @frederickjames says, so keep it tasteful and explain it in your App Review notes. Varying the paywall by traffic source or ad is allowed if done properly, he adds.

### What goes on it
- **Their goal, name and numbers,** restated.
- **A benefit headline.** Opal's is about gaining 2+ hours back, not about starting a trial.
- **Proof of the outcome:** a before/after from their data (Opal shows 6h 32m of daily screen time falling to 1h 49m), a week-by-week timeline, or a callback to the demo they just tried (Breathwrk).
- **2 or 3 plans,** anchored on the annual, with the billed amount clearest.
- **A trial timeline** if there's a trial: today, the reminder, the first charge.
- **A safety line** such as *Cancel anytime*. Jonathan Parra, a Superwall designer of 4,500+ paywalls, says a line like this belongs on 90% of paywalls, according to @WasimShips. Use it only if canceling really is easy.
- **Real social proof only,** and a visible close button. @seraleev refuses to hide the close button, push aggressive paywalls or play price games.
- **Restore Purchases, Terms of Use and Privacy Policy links.**

### Start from an archetype
No paywall wins everywhere. What works in fitness can flop in productivity. You don't have to start from a blank screen, either: Alex Slater says QUITTR's paywall began as a Superwall template with his own graphics added.

| Archetype | Looks like | Good for |
|---|---|---|
| Bullet list | Headline, 3–5 benefits, plans, safety footer | Everyone. Your control (the baseline you test against) |
| Journey | Week 1, week 4, month 3 | Habits, fitness, learning. @WasimShips reports +34% over a feature list |
| Before/after | Their number now beside their target | Trackers and coaching apps |
| Video | A phone-in-hand demo, made with a tool like Rotato | Visual or complex apps |
| Premium | Dark background, gold accents, minimal layout | Higher price points |
| Personal note | A plain letter from the founder | Simple apps. Stella, which uses one, makes $200K a month, [@anulagarwal](https://x.com/anulagarwal/status/2052252901574336755) reports |

### Details that tested well (self-reported)
- **A plain "Continue" button.** @WasimShips says it beat clever button text by 12–18% on 3 apps. @marclou argues the opposite: buttons should say exactly what happens next. Test both; Apple's payment sheet (the pop-up where people confirm a purchase) shows the price either way.
- **Familiar beats fancy.** @WasimShips's native-looking rebuild (2 hours) converted 11.8%, against 6.2% for his custom gradient design (3 days). Design craft is in [the design guide](../../benji-plan/references/design-overview.md).
- **Short plan names:** "Weekly", not "AI Assistant Weekly Plan".

**Paywall checklist**
```checklist
PAYWALL CHECKLIST
Offer
[ ] Headline states the outcome in the user's words
[ ] Uses what they told you: name, goal, numbers or plan
[ ] Before/after or timeline from their answers; every claim backed
[ ] 3-5 benefit lines at most
Plans and prices
[ ] 2-3 plans, always in the same order
[ ] The plan you want most people on is pre-selected and labeled
[ ] Billed amount and period are the most prominent price
[ ] Per-week figure is secondary and smaller
[ ] Prices set per country
[ ] Trial: length, price after, simple timeline
Trust
[ ] "Cancel anytime", and canceling really is easy
[ ] Only real ratings, reviews and press
[ ] Close button visible from the first second
[ ] Restore Purchases, Terms of Use and Privacy Policy links work
Flow
[ ] One main button, straight to Apple's payment sheet
[ ] At most one exit offer, never back to back
[ ] After payment: welcome screen and tomorrow's first action
Tracking
[ ] Events: viewed, plan picked, started, completed, canceled, closed
[ ] Variant and traffic source saved; numbers match App Store Connect
```
