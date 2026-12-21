# Know your numbers and run it like a business: Set up the company and the paperwork

## Set up the company and the paperwork

None of this brings in a download, but skipping it can cost you money you've already made: payouts held for a missing tax form, a rejection for a dead privacy link, a contractor who still owns your code. Most of it takes a few evenings, and much of it can happen while Apple reviews your enrollment. The checklist at the end puts it in order. This is general information, not legal or tax advice, so check the details with an accountant and a lawyer where you live.

### Individual or company: when to switch

- **Start as an individual.** It's the fastest Apple account to get approved, and your legal name shows as the seller. That's fine for a first app.
- **Switch when one of these is true:** the app pays you $1,000 or more in a month, you're about to sign contracts with freelancers or creators, you want a brand as the seller instead of your own name, or you might sell the app or bring in a partner.
- **Pick the company type with an accountant.** In the US, most solo app founders start with an LLC in their home state. Outside the US, ask first: a US company can add US filings on top of your own country's taxes. Stripe Atlas and Doola form US companies online, but only use one after an accountant where you live says it fits.
- **Moving the app is routine.** Apple can convert an individual membership to an organization once the company has a D-U-N-S number, and App Store Connect can transfer an app from one account to another. A transfer is also how you'd hand an app to a buyer, so keep the books clean from the start (see Exits: stay sellable (document numbers-own-the-money)).

### Set it up in this order

1. **Decide** whether you stay an individual for now or form the company.
2. **Tax ID.** In the US, get an EIN for the company. It's free on [irs.gov](https://www.irs.gov/businesses/small-businesses-self-employed/get-an-employer-identification-number), so skip sites that charge for it.
3. **A business bank account** and one card for everything the app spends on: ads, tools, AI and contractors. Nothing personal on it, so your monthly profit and loss takes minutes.
4. **Apple's business setup.** In App Store Connect, open Business: sign the Paid Applications Agreement, add the bank account and fill in the tax form (W-9 in the US, W-8BEN or W-8BEN-E outside it). Payouts wait until all three are done.
5. **Small Business Program.** Apply once you're enrolled. In most countries Apple's cut drops from 30% to 15%.
6. **The app's legal pages,** before you submit (next section).
7. **One contract template for anyone you pay,** before the first job.
8. **One hour with an accountant:** the company type, the share of each payout to set aside for tax, and which forms you owe. Then set up the books as in Books and taxes (see the document numbers-own-the-money).

### Your app's legal pages

- **Every app needs a privacy policy** at a public link, entered in App Store Connect and reachable inside the app. A subscription app also needs its Terms of Use (EULA) linked on the paywall and in the App Store description. Apple's standard EULA is fine if you link to it.
- **Write the policy from your SDK list.** List everything in the app that collects data: the Meta SDK, analytics, crash reporting, RevenueCat or Superwall, your AI provider and sign-in, with what each one collects. A generator like Termly gets you a first draft in under an hour. Then check every line against your list.
- **Make App Privacy match.** The same list answers App Privacy in App Store Connect. The policy, the App Privacy answers and your tracking prompt have to tell the same story.
- **Host both pages on your own domain,** next to your App Store redirect link, not in a shared doc that can break. When you add an SDK, update the policy and App Privacy the same day.
- **Sign-up means account deletion.** If people can create an account, they need a way to delete it inside the app. Apple rejects apps without one.
- **Get a lawyer's read once money comes in,** sooner if you sell in the EU or handle health data.

### Contracts with anyone you pay

Everyone you pay signs something before they start. Developers and designers: the agreement checklist in the freelancer job post. Creators: the creator agreement in [the creators guide](../../benji-grow/references/creators-overview.md) (see the document creators-overview), with usage rights and paid-post labels. Anyone getting equity: a lawyer-drafted agreement with vesting and a cliff (see Co-founders and equity (document numbers-team-stay-small-buy-volume)). Keep every signed copy in one folder, one file per person.

### Names, trademarks and sensitive apps

- **Check the name before you fall for it.** Search the App Store, the USPTO trademark search (and TMview, the EU's, if you'll sell there), the .com and the social handles. If an app or brand in your category already uses the name, pick another one now. A forced rename after launch means new screenshots, new handles and a new keyword set.
- **Keep other brands out of your listing.** Don't put another company's trademark in your name, subtitle or keyword field. Apple can reject the app, and the owner can file a complaint against it.
- **Some apps carry extra rules:** apps for children under 13 (COPPA in the US, plus Apple's Kids Category limits on analytics and ads), health apps that could read as medical advice, and apps that move money. If yours is one of these, get advice before launch and claim only what you can prove.

#### Business and legal setup checklist (Checklist)

```
BUSINESS AND LEGAL SETUP · [app]
Seller: [individual for now / company: type, where]
I'll form a company when: [first $1,000 month / first contract / a buyer or partner]

MONEY
[ ] Tax ID for the company (in the US, an EIN, free on irs.gov)
[ ] Business bank account: [bank]
[ ] One card for ads, tools, AI and contractors, nothing personal on it
[ ] Tax set-aside: [X]% of every payout, rate from my accountant
[ ] One hour with an accountant: [date]

APPLE
[ ] Paid Applications Agreement active
[ ] Bank account and tax form done in App Store Connect, Business
[ ] Small Business Program applied: [date]

APP LEGAL PAGES
[ ] SDK list: [Meta SDK, analytics, crash reporting, RevenueCat or Superwall, AI provider, sign-in]
[ ] Privacy policy at [URL on my own domain], matching the SDK list
[ ] App Privacy answers in App Store Connect match the policy
[ ] Terms of Use (EULA) linked on the paywall and in the description: [my own / Apple's standard]
[ ] Account deletion inside the app (only if people can sign up)

PEOPLE
[ ] Contractor agreement with IP assignment and confidentiality: [link]
[ ] Creator agreement from the creators guide: [link]
[ ] Any equity in writing, with vesting and a cliff, checked by a lawyer

NAME
[ ] Searched the App Store, USPTO, TMview, the .com and the handles: [date]
[ ] No other company's trademark in my name, subtitle or keywords
```
