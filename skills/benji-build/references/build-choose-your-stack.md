# Build your app fast with AI: Choose your stack

## Choose your stack
Users never ask what framework you used. @aureliuscajigas says the tool matters far less than people assume; customers care whether the app fixes their problem. Choose what you and your AI can debug, check it supports your features, and keep it. Switching halfway is the expensive mistake.

### SwiftUI or React Native with Expo
**SwiftUI** is Apple's framework for building screens in Swift, inside Xcode on a Mac. **React Native** lets you write one JavaScript or TypeScript app for iOS and Android, and **Expo** is the toolkit on top that handles setup, builds and many device features.

| | SwiftUI | React Native with Expo |
|---|---|---|
| Runs on | Apple devices | iOS and Android |
| Pick it when | the app is iPhone-only, uses Apple features (on-device Apple models, widgets, extensions) or must feel fully native | you know some web code, Android is planned, or you want JavaScript libraries |
| Watch for | Xcode signing and build settings | some native pieces need extra setup; Android can behave differently |

Still torn? iPhone-only and Apple-heavy: SwiftUI. Otherwise: Expo. Either way, start from standard system components. @WasimShips rebuilt a custom gradient paywall to look like Apple's own subscription screens in 2 hours, against 3 days for the original, and says conversion rose from 6.2% to 11.8%.

Alex Slater builds iOS-only, in SwiftUI. He says iOS simply makes the most money, which he puts down to the US: the biggest economy, where in his view nearly everyone has an iPhone. That route needs a Mac, because Xcode only runs on macOS.

Problems people report:
- **Design hand-off through an MCP** (Model Context Protocol, a standard that lets AI tools plug into other apps). [@froessell](https://x.com/froessell/status/2036409533560480236), a product designer at a big online retailer, tried to have Cursor rebuild a Figma design in SwiftUI through one. It took 15 minutes to connect, the spacing and colors came out wrong, and he gave up 45 minutes later. His eventual fix for AI not knowing his product's look was a written design file (next section).
- **Platform differences.** [@betomoedano](https://x.com/betomoedano/status/2084074527097569772) built notification action buttons in Expo and found them dependable on iOS even after a force-quit, and shakier on Android, where he points to a background task via `expo-task-manager`. Test each platform, and test old phones too (see the analytics section).

### Backend: maybe none
A backend is your app's server side: database, sign-in, file storage and code that runs off the phone. You need one when you call a paid AI model (the key must never sit in the app), when users need accounts, sync or sharing, when you add social features (@rossark0's optional leaderboard tab hit 58%+ adoption, by his count), or when you want to act on subscription events, like a tasteful win-back offer after a cancellation.

- **Supabase:** hosted Postgres with sign-in, storage and server functions. Good when your data looks like tables. Switch on Row Level Security, rules that limit which rows each user can read or write, on every table from day one.
- **Firebase:** Google's backend with a document database, sign-in, functions and crash reporting in one console. Write its security rules before launch. In Alex Slater's build, the agent said the project needed Blaze, Firebase's pay-as-you-go plan, and he told it to turn it on. It bills by use, so set the caps and alerts from the AI cost section first.
- **Your own small server:** [@levelsio](https://x.com/levelsio/status/2109352968122515681), a solo founder who [reports](https://x.com/levelsio/status/2102739359715774665) $200K to $250K a month and about 94.5% profit, says his only business services are AI inference (running models), a Hetzner server, Cloudflare storage and Backblaze backups.

The reported mistakes are the same everywhere: keys in the app, open rules, a server that believes the app, public file storage.

### The rest of the stack
| Layer | Version one | Add later when |
|---|---|---|
| Data | on the phone | you need sync or accounts |
| Backend | none | AI calls, accounts, social, webhooks |
| Subscriptions | RevenueCat, Superwall or Adapty | — |
| Analytics | Mixpanel or similar | — |
| Crashes | Xcode Organizer plus Sentry or Firebase Crashlytics | — |
| Ad attribution | only if you'll run ads: Meta's SDK (its code library) | an MMP once you're spending ([the ads guide](../../benji-grow/references/ads-overview.md)) |

Use an established subscription service rather than raw StoreKit, Apple's purchase framework. @jakecastilloooo notes that a couple of providers dominate because they work. @rossark0 runs RevenueCat behind a hard paywall screen he built himself.
