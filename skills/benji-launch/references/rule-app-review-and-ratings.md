# Rule: App Review and rating-prompt rules

From the guide ["Launch on the App Store and get found"](app-store-overview.md), sections "Build it to pass App Review" and "Collect ratings and reviews, honestly".

## Subscription disclosures (the rule)

> "On the paywall, show each plan's name and what it includes, the billing period, and the full price that will be charged, more prominent than any per-week or per-day figure. For a free trial, state how long it lasts, the price after it ends, and that it renews automatically unless cancelled. Add a visible close button, a working Restore Purchases button, and links to your terms of use and privacy policy."

@seraleev makes this a rule: never hide the close button, never pressure people, never play games with the price.

## The rejections first-timers hit

- A crash, a dead button or placeholder content (test the exact build in TestFlight; remove anything marked coming soon).
- The reviewer is stuck at your login (add a working demo account that doesn't need a code sent to your phone).
- Missing privacy or terms links (in App Store Connect, the description or EULA field, and inside the app).
- No way to delete an account inside the app.
- The first subscription wasn't submitted with an app version.
- The listing doesn't match the app; no competitor names, other brands or prices in the name, subtitle or keywords.
- Vague permission requests, clones or near-identical apps, thin website wrappers.

## Tactics that draw rejections

- **Not allowed:** offers inside Live Activities; notification floods (1–2 opted-in marketing notifications a week, with an in-app opt-out, is treated as a safe ceiling); fake countdowns or random offers; charging for what iOS does for free; fake testimonials; rewards for good reviews; ad tracking without the ATT prompt.
- **Gray areas (explain in review notes):** several paywalls in one onboarding; an offer when someone abandons payment or closes the paywall.
- **Recently tightened:** free-trial toggles, discounts right after the onboarding paywall, rating requests during onboarding.

## Rating prompt rules

- Ask right after a value moment (a first saved photo, finished workout or generated result). A widely shared claim: asking on first launch tends to give a median 3.0–3.5, asking after a value moment 4.5 or more.
- Use Apple's built-in StoreKit prompt; custom review pop-ups aren't allowed. Apple shows it at most 3 times a year per person.
- Never offer rewards, discounts, features or money for a review, and never buy or fake reviews.
- Don't filter with a "Do you love the app?" screen that sends only the yeses to the prompt.
- Never make the ask a required step. If onboarding is only questions, wait for the first win inside the app.

## When to apply it

Before every submission, and whenever you change the paywall, notifications or rating prompt. Guidelines change and reviewers differ, so check the current App Review Guidelines.
