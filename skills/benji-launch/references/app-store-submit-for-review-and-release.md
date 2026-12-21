# Launch on the App Store and get found: Submit for review and release

## Submit for review and release

### Fill in App Store Connect

While the build processes, fill in the rest in [App Store Connect](https://appstoreconnect.apple.com). Slater does the whole thing on screen. Press **Save** on each page before you leave it; he nearly moved on without saving once.

1. **The version page.** Drop the screenshots into the right size slots, then add the promotional text, description and keywords. A rough first draft gets you through, but finish the keywords, name and subtitle with the search rules before you submit: they only change with a new version. Lower down:
   - **Support URL** (required): a live page on your own website with a way to contact you. Slater points out you need a site for this.
   - **Marketing URL** (optional). Type full addresses, starting with `https://`.
   - **Copyright:** the owner's name, usually with the year, such as 2026 Your Studio LLC.
   - **Build:** click Add Build, choose the processed upload and answer the encryption question.
   - **App Review Information:** say whether sign-in is required (if it is, add the demo account), give a real name, phone number and email, and paste your review notes (next section). Slater typed a made-up number to keep his own off camera and tells viewers to enter theirs.
     *The version page › Build: click Add Build and choose the processed upload. Screenshot: Apple's App Store Connect Help*
2. **App Information.** The subtitle, a primary and optional secondary category (Slater put his menu scanner in Health & Fitness, with Food & Drink second), whether the app shows content others own, and the age rating questions. For an app with none of the content those questions list, the honest answer was no throughout, as it was for him. Since 31 Jan 2026 the questions also cover features such as messaging, user-generated content and ads, with new 13+, 16+ and 18+ ratings, so answer each one ([Apple’s age ratings guide](https://developer.apple.com/help/app-store-connect/reference/app-information/age-ratings-values-and-definitions)).
   *App Information: bundle ID, SKU, primary language and the primary and secondary categories. Screenshot: Apple's App Store Connect Help*
   *App Information › Age Ratings: click Set Up Age Ratings and answer every question. Screenshot: Apple's App Store Connect Help*
3. **Pricing and Availability.** This prices the download itself, not your plans. A subscription app is free to download: set it to $0 and choose your countries and regions (he picks all of them). Create the plans in the Subscriptions section and attach them to your first version. Slater then links them to Superwall, the paywall tool he uses to test paywall versions against each other ([the paywalls guide](../../benji-money/references/paywalls-overview.md)).
   *Pricing and Availability: Add Pricing (set the download to free), then Set Up Availability for your countries. Screenshot: Apple's App Store Connect Help*
4. **App Privacy.** Add your privacy policy URL, answer the data questions, then press **Publish**, a separate step from Save. His app collects nothing, so he says so. If yours collects anything, through your own code or an SDK, declare it.
   *App Privacy: add the privacy policy URL, click Get Started to answer the data questions, then Publish. Screenshot: Apple's App Store Connect Help*
5. **Add for Review.** Press it as soon as the build is attached: App Store Connect tells you what's missing. Slater's run flagged, in turn, the privacy policy, the category, his contact details, the price, and a question on whether the app is a regulated medical device (software that health regulators oversee); his isn't. Fix each item and press it again until it goes through. Submit for Review comes next (below).

He typed placeholder web addresses to keep the demo short. On your real submission, every link has to open a live page.

### Write review notes

Review notes explain anything a reviewer might misread. @frederickjames, who sorts tactics into allowed, grey and banned, advises describing every grey-area feature here and getting Apple's explicit approval, rather than hoping it slips through.

**App Review notes template**

```text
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

### Submit and control the release

- Submitting takes 2 steps. `Add for Review` puts your version and any in-app purchases into a submission; `Submit for Review` sends it. Plenty of first-timers stop after the first.
  *After Add for Review, the Draft Submission panel lists what goes to review: click Submit for Review to send it. Screenshot: Apple's App Store Connect Help*
- Choose **manual release**, so approval doesn't put the app live before your marketing is ready.
- Submit at least a week before launch day, so 1 rejection doesn't move your date.
- **Expedited review** is a request form for real emergencies, such as a critical bug fix or a launch tied to a fixed event. Apple can say no.
- If you're rejected, Apple's message names the guideline. Fix exactly that, reply in App Store Connect with what changed (a short screen recording helps), and resubmit. If the reviewer misread the app, explain politely; if you still disagree, you can appeal to the App Review Board.
  *A rejection in App Review: click Reply to App Review, say what changed and attach a screen recording. Screenshot: Apple's App Store Connect Help*

**Pre-submission checklist**

```checklist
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
