# Templates: Launch on the App Store and get found

## Launch on the App Store and get found

#### Listing copy template (Template)

```
NAME (30 max)
[Brand]: [Main keyword phrase]

SUBTITLE (30 max, no words from the name)
[Second keyword phrase, written as a benefit]

KEYWORD FIELD (100 max: commas, no spaces, no repeats)
[synonym],[related problem],[long-tail word],[feature],[audience],[outcome]

PROMOTIONAL TEXT (170 max, editable any time)
[Launch news, season or event] + [one-line benefit]

DESCRIPTION
[Line 1: the outcome, in one sentence]
[Line 2: who it's for and what makes it different]
- [Benefit 1, starting with a verb]
- [Benefit 2]
- [Benefit 3]
[Proof: real rating, user count, press or Apple feature. Only if true and current.]

SUBSCRIPTION
[App name] Premium includes [what]. Plans: [period and price for each].
[Trial length, then the price after it.]
Payment is charged to your Apple Account. It renews automatically unless turned off
at least 24 hours before the current period ends. Manage or cancel in account settings.
Terms of Use: [URL]
Privacy Policy: [URL]
```

#### Screenshot storyboard template (Template)

```
SLOT 1  THE PROMISE (likely visible in search results)
        Headline: [Verb] [outcome] [speed or ease], 2-7 words
        Visual: the magic moment, real UI, big
        Test: can a stranger say what the app does from this frame alone?
SLOT 2  THE TRANSFORMATION: [Their input] in, [result] out (before | after)
SLOT 3  THE DIFFERENCE: No [pain]. Just [result].  OR  The [simplest] way to [job]
SLOT 4  MADE FOR YOU: A [plan / score / feed] built for your [goal]
SLOT 5  CORE FEATURE: [Feature], so you [benefit]
SLOT 6  PROOF: [real rating / user count / Apple feature / press], true and current
SLOT 7  THE RANGE: a grid of varied results
SLOT 8  PROGRESS (optional): [streak / results over time]

EVERY SLOT
- 1 idea, readable at thumbnail size, high contrast
- Same promise and wording as your best ad or creator video
- Text AND visuals localized for each market
```

#### Review-prompt timing plan (Template)

```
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

#### App Review notes template (Template)

```
WHAT IT DOES: [App] helps [who] [do what]. Main flow: [step] -> [step] -> [result].
DEMO ACCOUNT: [email] / [password] (no verification code needed)
HOW TO TEST: [steps to the main feature]. Subscriptions appear [where]: [plans, prices].
ACCOUNT DELETION: Settings > [path]
PERMISSIONS: [permission] is requested only when the user [action], so that [benefit].
NEEDS CONTEXT: [offer when the paywall closes: when, how often, what]
               [marketing notifications: opt-in screen, frequency, opt-out]
               [AI features: provider, data sent, where the user agreed]
               [anything needing special hardware or a location]
CONTACT: [name], [phone], [email]
```

#### Pre-submission checklist (Checklist)

```
ACCOUNT
[ ] Paid Applications Agreement, tax and banking complete
[ ] Small Business Program application sent
[ ] Prices and local prices set
[ ] App itself set to $0 in Pricing and Availability; plans set up as subscriptions

BUILD
[ ] Tested through TestFlight on 2+ real iPhones
[ ] No crashes, placeholder screens or coming-soon buttons
[ ] Buy, cancel, restore and trial tested in the sandbox
[ ] Each permission prompt gives a specific reason
[ ] Account deletion works inside the app (if accounts exist)
[ ] Rating prompt fires only after a value moment
[ ] Export compliance answered; SDKs updated with privacy manifests

PAYWALL
[ ] Plan names, periods and full billed prices clear
[ ] Billed price is the most prominent price
[ ] Trial length, price after trial and auto-renewal stated
[ ] Visible close button; Restore Purchases works
[ ] Terms and privacy links work
[ ] No fake timers, hidden buttons or surprise offers

LISTING
[ ] Name (30), subtitle (30), keywords (100): no repeated words
[ ] No competitor names, trademarks or prices in metadata
[ ] Description ends with subscription terms and both links
[ ] Privacy policy and support URLs added, and both pages load
[ ] Screenshots show the real app at the sizes App Store Connect asks for
[ ] App Privacy answers cover every SDK and are published; age rating, content rights and categories set

SUBMISSION
[ ] Demo account added (no verification code needed)
[ ] Real contact name, phone and email in App Review Information
[ ] Review notes written
[ ] First in-app purchases attached to this version
[ ] Manual release selected
[ ] Added for review AND submitted for review
```
