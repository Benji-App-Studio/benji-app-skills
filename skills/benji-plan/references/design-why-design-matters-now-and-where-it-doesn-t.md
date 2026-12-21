# Make it look and feel premium: Why design matters now, and where it doesn't

## Why design matters now, and where it doesn't

Building an app is no longer the hard part. [@jakecastilloooo](https://x.com/jakecastilloooo/status/2072667908040224839), the operator who scaled Cal AI, puts the barrier to building close to zero. So far more apps compete for each download, and many look alike, because coding agents fall back on the same generic style when nobody shows them better.

That makes design a filter:

- **People arrive suspicious.** As [@bidah](https://x.com/bidah/status/2053071057737679138) points out, many have paid for an app with a glossy store page and found an empty shell behind the subscription. By the time they see your price, they've already made up their mind about trusting you. Alex Slater adds that typos and a rushed feel make people wary of paying, while an app that feels premium makes them believe it will solve their problem.
- **One impression colors the rest.** The halo effect is our habit of judging a whole thing by one strong impression. One premium-feeling screen lifts everything; one clumsy screen drags it all down.
- **Crowded niches have a quality floor.** [@seraleev](https://x.com/seraleev/status/2010013060333769098), who runs a portfolio of apps and mostly launches into existing categories, says his app must at least match the leaders.
- **For simple utilities, feel is the product.** A timer or a journal can win a home-screen spot on experience alone.

Now the other side. Founders with real results found that prettier did nothing:

- [@terencepli](https://x.com/terencepli/status/2103242367570428245) says that before Emma scaled to a reported 3M ARR, his team spent 6 months raising the share of downloads that paid from 0.5% to 3.5%. A cleaner-looking onboarding was one of the failed tests. So were 4 completely different designs of the in-app curriculum: trial-to-paid didn't move.
- @jakecastilloooo says the Cal AI team barely touched in-app polish until revenue was in the millions, and argues that speed has replaced taste as the real advantage.
- @WasimShips spent 3 days on a custom paywall full of gradients and animation, and it converted at 6.2%. A 2-hour rebuild that looked like Apple's own subscription screen hit 11.8% (one app, self-reported).
- [@anulagarwal](https://x.com/anulagarwal/status/2052252901574336755) says Stella makes $200K a month with a plain paywall written like a personal note.

**How to settle it.** Both camps are right about different things. The failed tests were decoration. The wins come from clarity (people get it instantly), trust (it looks safe and honest) and feel (it responds, shows progress and rewards effort). Even [@heysatya_](https://x.com/heysatya_/status/2071225781263782294), whose studio designs apps for clients, says founders don't pay for pretty: if people can't grasp the app right away and feel like returning, the design has failed. Premium is what people feel when all 3 are present. Work in that order, and only on screens people actually see.

### Design is positioning

Design also tells people who an app is for, and that can win a market someone else has already proved. Alex Slater's quit-porn app, QUITTR, entered a category that clearly paid: a rival he says made $100K a month. But the rival, full of photos of random people, came across as a therapy app, and he judged that nobody his age would download it, let alone pay. So he set out to "make quitting porn cool" for his generation, Gen Z: a modern, polished app that felt like joining a mission rather than starting treatment, which people could pay for without feeling ashamed. He reports QUITTR passed 2 million downloads, and says it would never have got that far with the rival's look.

Timing helped, he says. A popular self-improvement creator was telling young men to quit porn, and viewers who wanted to stop searched the App Store. In his telling, they picked the app that looked cool and modern over the one that looked like therapy. When a trend sends people to search, the option that matches who they want to be tends to win the download.

This doesn't contradict the failed design tests above. QUITTR's look changed who the app was for, not just how polished it was.

- **Look for a proven category whose leaders look wrong for a group of people.** Their revenue proves the need. The mismatch is your opening.
- **Design for the identity, not only the problem.** Ask what your audience would be glad to have on their home screen and what would make them cringe. For a private or stigmatized problem, a design that removes shame is part of the product.
- **Make it feel like joining something.** Alex Slater's advice: put in the extra work, so people feel they're joining something that someone really put time into.
- **Carry it to the store page.** Searchers compare your icon and screenshots with the leader's at a glance ([the App Store guide](../../benji-launch/references/app-store-overview.md)).

### Where polish pays first

| Priority | Moment | Good enough looks like |
|---|---|---|
| 1 | App icon | Bright, simple, one idea, readable when tiny |
| 2 | First screen and first 10 seconds | One promise, one action, the product shown fast |
| 3 | Core action and success moment | Instant feedback, a visible result, a small celebration |
| 4 | Onboarding screens | Consistent, visible progress, feels like a conversation |
| 5 | Paywall (visual craft only) | Familiar, readable, honest price and terms |
| 6 | Empty, loading and error states | One helpful sentence and one next step |
| 7 | Settings and profile | Native defaults and no bugs |

One caveat on the order. If your paywall comes at the end of onboarding, everyone sees onboarding and the paywall, and only payers see what's behind them. Alex Slater says that's where most of your early hours belong, not in weeks of swapping fonts or making the core feature more accurate, and @jakecastilloooo likewise says to optimize the paywall first, then onboarding, then everything else. In that setup, move rows 4 and 5 above row 3, and show the core action inside onboarding (see The first 10 seconds).

[The paywalls guide](../../benji-money/references/paywalls-overview.md) covers what onboarding asks and where the paywall goes. [The App Store guide](../../benji-launch/references/app-store-overview.md) covers screenshots and the App Store listing.

### What cheap looks like

Vibe-coded is the insult for an app obviously thrown together with AI. The usual tells:

- Purple-to-blue gradients and glows nobody asked for.
- Random values: a 13 px corner here, 10 px there, a different timing on every screen.
- Default easing, plain fades, or bounce on everything.
- One dark, blurry shadow under every card.
- Icons from mixed sets with mixed stroke widths.
- Stock everything: untouched SF Symbols on the tab bar and the default font on every screen, with nothing of your own. Alex Slater calls this the mistake he sees most (see Start native).
- 4 accent colors and 3 equal buttons on one screen.
- A bare spinner or a `No data` message instead of a designed state.
- Tiny text, too much text, typos, and copy that could belong to any app.

Every one of these has a fix below.
