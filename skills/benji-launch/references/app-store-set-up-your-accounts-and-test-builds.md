# Launch on the App Store and get found: Set up your accounts and test builds

## Set up your accounts and test builds

Your first launch is mostly admin. [@xburak](https://x.com/xburak/status/2103904231581159507)'s list of what a first iOS launch involves includes certificates and key files, tax and bank forms before any revenue, privacy questions for every SDK, subscriptions that won't load in testing, expiring test builds, and rounds with reviewers. None of it is hard, but all of it takes time, so start in the week you start building.

### Pick the right developer account

Publishing needs a paid Apple Developer Program membership (US$99 a year at the time of writing).

- **Individual:** quick to set up. Your personal legal name appears as the seller.
- **Organization:** your company name appears as the seller. You need a legal entity and a D-U-N-S number, a free business ID from Dun & Bradstreet that Apple uses to verify companies. Verification is slower, so start early if you're building a brand you want to grow or sell.

App Store Connect uses 3 IDs that confuse everyone. The **Bundle ID** is the app's permanent technical name (like `com.yourstudio.appname`), set in Xcode and fixed once a build is uploaded. The app's **Apple ID** is the number App Store Connect gives your app record, not your login. The **SKU** is a private code for your own records. Store any `.p8` key files (for push notifications and subscription tools) safely: each downloads only once.

### Money: Apple's cut, payouts and local prices

- **Sign the Paid Applications Agreement and add tax and banking details** in App Store Connect. Until you do, you can't sell, and an unsigned agreement is a common reason subscriptions won't load while you test.
  *App Store Connect › Business › Agreements: click View and Agree to Terms on the Paid Apps Agreement, then add tax and banking. Screenshot: Fuego's help centre*
- **Apply to the App Store Small Business Program.** Apple's standard commission is 30% in most countries (in the EU it's 26% from 1 Oct 2026, 15% for small businesses; in Japan, 21% + 5% since Dec 2025). Developers with under $1 million a year in App Store proceeds can apply to pay 15%. It isn't automatic. Separately, once a subscriber has paid for a full year, Apple's cut on that subscription drops to 15%. Check [Apple’s current terms](https://developer.apple.com/app-store/small-business-program/).
- **Plan for the payout delay.** [@simonecanciello](https://x.com/simonecanciello/status/2082154366803312796) and [@ereniroh](https://x.com/ereniroh/status/2055385348021141969) both describe waiting 45+ days for Apple's money (Apple pays within 45 days after the end of its fiscal month, so it can take up to about 2.5 months), which hurts if you pay creators or ads up front. @ereniroh reports using RevenueCat's early-payout option to get 80% of his Apple revenue early, for a 2.5% fee. RevenueCat's [Early Payouts](https://www.revenuecat.com/early-payouts) arrive the next business day, need a US company and are still in beta.
- **Set local prices.** Apple fills in other countries' prices from your base price; you can override them. [@frederickjames](https://x.com/frederickjames/status/2114347402819690646), an indie founder who reports $13,000 a month, illustrates it with a $10 US plan that becomes $4 in the Philippines.
- **Web checkout** (selling subscriptions on your own site) follows rules that differ by country and keep changing. In the US, linking out is allowed; in Aug 2026 Apple proposed a 15% fee on those sales, still pending. Check them, and get advice, first. Pricing strategy is [the paywalls guide](../../benji-money/references/paywalls-overview.md).

### Upload your first build

TestFlight and App Review both start from a build in App Store Connect. [Alex Slater](https://www.youtube.com/watch?v=FvY8RZHTwTU&t=6357s), who says his first app passed 2 million downloads, uploads one live in a 6-hour tutorial. The steps:

1. In Xcode, choose **Product > Archive** to compile the release version of your app. Expect a few minutes; bigger apps and slower Macs take longer.
2. When the Archives window opens, select the new archive, click **Distribute App**, pick **App Store Connect** and confirm.
   *Xcode › Window › Organizer › Archives: select the archive and click Distribute App. Screenshot: Apple's Xcode documentation*
   *Pick TestFlight & App Store (the current name of the App Store Connect option) and click Distribute. Screenshot: Apple's Xcode documentation*
3. If your app has no App Store Connect record yet, Xcode offers to create one here (you can also make it first with the + button on the Apps page). You give it a name and an SKU. The name must fit in 30 characters and can't already belong to another app. Slater's first choice was too long, so keep a few backups ready.
   *App Store Connect › Apps › + › New App: platform, name, primary language, bundle ID and SKU. Screenshot: Apple's App Store Connect Help*
4. If the upload fails because the bundle ID is already in use, choose a new one: like a username, each bundle ID belongs to just 1 app. Slater hit this, he thinks because he had changed his app's identifier, and his AI coding tool sorted it out. His tip for a taken ID is to add a few extra letters or numbers.
5. App Store Connect then needs a few minutes to process the build. Start on the listing meanwhile (the steps are under Submit for review and release). Your icon appears on the app's record once processing is done.

### Test every build with TestFlight

TestFlight is Apple's beta-testing app. Internal testers (your App Store Connect team) get each build once it finishes processing. External testers join by email or a public link, and the first build you share with them gets a short Beta App Review: a free preview of what App Review will flag. Builds expire after 90 days. Purchases run in Apple's sandbox, a test payment environment where nobody is charged, so try every money path: buy, cancel, restore, trial start and trial end.
*TestFlight › Internal Testing › App Store Connect Users: Add Builds, then Invite Testers. Screenshot: Apple's App Store Connect Help*
*An external group › Testers: click Create Public Link to let anyone join. Screenshot: Apple's App Store Connect Help*

Then run a hostile test. Quit halfway through onboarding and reopen. Leave fields empty, type nonsense, deny every permission, go offline, come back the next morning. Finally, hand the phone to someone who has never seen the app, stay silent, and watch where they stall. Every stall you fix is one less reason for a user, or a reviewer, to give up.
