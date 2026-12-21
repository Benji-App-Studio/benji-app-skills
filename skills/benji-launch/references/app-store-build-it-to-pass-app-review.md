# Launch on the App Store and get found: Build it to pass App Review

## Build it to pass App Review

App Review is a person, not a script. A reviewer installs your build, tries the main flow, compares it with your listing, and checks your purchase screens and privacy answers. Can't get in, can't find what the screenshots promised, or hit a crash: rejected. Read Apple's App Review Guidelines (5 parts: safety, performance, business, design, legal) before you build the paywall, because several rules change what you build.

### The rejections first-timers hit

| What goes wrong | How to prevent it |
|---|---|
| A crash, a dead button or placeholder content | Test the exact build in TestFlight on a real phone. Remove anything marked coming soon. |
| The reviewer is stuck at your login | Add a working demo account in App Review Information. It must not need a code sent to your phone. |
| Missing privacy or terms links | Put your privacy policy URL in its App Store Connect field, link your terms of use at the end of the description (or use the EULA field), and link both inside the app. A missing description link is a classic first rejection. |
| No way to delete an account | If people can create an account, they must be able to delete it inside the app. |
| The first subscription wasn't submitted | Your first in-app purchases are reviewed with an app version. Attach them before you submit. |
| The listing doesn't match the app | Screenshots must show the real app. No competitor names, other brands or prices in the name, subtitle or keywords. |
| Vague permission requests | Give a specific reason in each prompt, and explain the benefit on your own screen first, as Opal's onboarding does. |
| A clone, or many near-identical apps | Apple rejects copycats and template spam. A busy niche is fine; a lookalike isn't. |
| A thin wrapper around a website | Give the app real features of its own. |
| Third-party login only | Google or similar login may also require a privacy-focused option such as Sign in with Apple. Check the current rule. |

Not every warning is a rejection. **Missing Compliance** is Apple's export-encryption question: if you only use standard encryption such as HTTPS, set `ITSAppUsesNonExemptEncryption` to `NO` in Info.plist (your app's settings file). Skip that and App Store Connect asks the same question when you attach the build. An app that relies only on the encryption built into iOS answers *None of the algorithms mentioned above*, the option Slater picks on screen. **Invalid Binary** means an upload failed Apple's automatic checks; the email names the broken rule.

Answer the App Privacy questions for your code and every SDK (third-party code library), including any AI provider that receives user data. Use SDK versions that ship a privacy manifest, the file declaring what data and sensitive system features they touch.

### Subscription disclosures

On the paywall, show each plan's name and what it includes, the billing period, and the full price that will be charged, more prominent than any per-week or per-day figure. For a free trial, state how long it lasts, the price after it ends, and that it renews automatically unless cancelled. Add a visible close button, a working Restore Purchases button, and links to your terms of use and privacy policy.

[@seraleev](https://x.com/seraleev/status/2010013060333769098), who runs a portfolio of apps, makes this a rule: never hide the close button, never pressure people, never play games with the price. Auto-renewal terms are also consumer law in many countries. If you're unsure, get your paywall and terms checked.

### Tactics that draw rejections

Combining what several operators report:

- **Not allowed:** offers inside Live Activities (live updates on the lock screen). Notification floods: @frederickjames, who works with apps earning $5K to $150K a month, treats 1–2 opted-in marketing notifications a week as a safe ceiling, with an in-app opt-out. Fake countdowns or random offers. Charging for things iOS does for free, such as plain camera access. Fake testimonials. Rewards for good reviews. Ad tracking without the App Tracking Transparency (ATT) prompt.
- **Grey areas:** several paywalls in a single onboarding, or an offer when someone abandons the payment sheet or closes the paywall. Explain these in your review notes and keep them simple and truthful. [@jakemor](https://x.com/jakemor/status/2077591686193004610), a paywall-tool founder, says a head of App Review confirmed to him that the test is whether the offer is spammy, judged against your whole app.
- **Recently tightened:** [@jakecastilloooo](https://x.com/jakecastilloooo/status/2080670471394091502), the operator behind Cal AI, reports crackdowns on free-trial toggles, on discounts right after the onboarding paywall, and on rating requests during onboarding.
