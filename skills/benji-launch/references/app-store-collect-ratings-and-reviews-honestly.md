# Launch on the App Store and get found: Collect ratings and reviews, honestly

## Collect ratings and reviews, honestly

Your star rating sits beside your name in every search result. You code the prompt before you submit, so plan it now.

### Timing decides your average

- A widely shared claim from @zzwitz, quoted by [@maubaron](https://x.com/maubaron/status/2059316726987157949), holds that asking on first launch tends to give a median rating of 3.0–3.5, while asking right after a value moment (the first saved photo, finished workout or generated result) tends to give 4.5 or more.
- @maubaron's app, with 22,000+ reviews at 4.9 stars, asks at 4 points: during onboarding, right after its aha moment, at the end of onboarding, and 24 hours later for paying users. He puts the review rate at 15%, and its onboarding lets people use the app before the ask.
- Cal AI's playbook, as @jakecastilloooo describes it, also asks ahead of the paywall, just after something delights the user, yet he reports Apple has since pushed back on rating requests during onboarding.

To square these: the value moment matters, not the screen. Ask right after someone has used the product and got a result. If your onboarding includes a real first use (a scan, a generated result), asking there is defensible. If it's only questions, wait for the first win inside the app. Never make the ask a required step.

### Rules for the prompt

- Use Apple's built-in rating prompt from StoreKit (Apple's framework for purchases and the store). Custom review pop-ups aren't allowed.
- Apple shows it at most 3 times a year per person and decides whether it appears at all, so spend those chances well.
- A *Rate the app* row in settings that opens your review page is fine.
- Never offer rewards, discounts, features or money for a review, and never buy or fake reviews. Apple treats manipulating ratings, reviews or charts as grounds for removal from the developer program.
- Don't filter. A *Do you love the app?* screen that routes only the yeses to the prompt hides problems and inflates your average. Offer everyone a feedback option instead.

### Reply and learn

- Reply publicly in App Store Connect to every 1–2 star review that names a real problem: thank them, say what you're fixing, and follow up when it ships. Reviewers can still update their review.
- Read all reviews weekly as product research. [@chhddavid](https://x.com/chhddavid/status/2103052210904989770)'s launch advice is a loop: ship, send people to it, read the reviews, fix, ship again.
- You can reset your rating summary with a new version, but only once you've fixed what the low ratings were about.

**Review-prompt timing plan**

```text
NEVER ASK
On first launch | before the core action | after an error, crash, failed payment
or long wait | in the middle of a task | as a required step | with a reward attached

MOMENT 1  FIRST REAL WIN
          Trigger: right after [first scan / plan generated / first session finished]
          Inside onboarding only if the user has genuinely used the product
MOMENT 2  REPEAT WIN
          Trigger: [3rd session / 3-day streak / 2nd saved result],
          at least [X] days after moment 1, with no open support complaint
MOMENT 3  HAPPY PAYING USER
          Trigger: about 24 hours after the subscription starts, if they've used the app since

ALWAYS ON
Settings > Rate [App name]  (opens your App Store review page)
Settings > Send feedback    (email or in-app support, shown to everyone)

TRACK WEEKLY
Rating and rating count per country
Top 3 themes from 1-2 star reviews -> the next update's fix list
```
