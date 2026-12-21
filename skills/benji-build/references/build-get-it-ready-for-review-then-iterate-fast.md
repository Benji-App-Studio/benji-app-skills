# Build your app fast with AI: Get it ready for review, then iterate fast

## Get it ready for review, then iterate fast

### Try to break your own app
@chhddavid is blunt about this: use the app constantly, like a user, and you'll find many small things that only made sense to you because you built them. Do it on a real iPhone, ideally an old one, and again after a force-quit, when notifications and lock-screen actions behave differently.

Alex Slater draws the line between fast and sloppy at the core feature: it must work for anyone who pays. Charge for something broken and people feel scammed, warn others on Reddit and leave bad App Store reviews. His own launch bar is that he would use and pay for the app himself. That's a gut check; your analytics are the real test.

**Pre-release checklist (build side)**
```checklist
BREAK IT
[ ] Fresh install: icon to first win with no help
[ ] Every permission denied: the app still works and explains why it asked
[ ] Quit mid-onboarding, reopen: it resumes sensibly
[ ] Empty fields, absurd input, huge pasted text, airplane mode, slow network
[ ] Force-quit, then use notifications, widgets and lock-screen actions
[ ] Next morning: does the reason to return show up?
[ ] Oldest iPhone you can borrow, large text, dark mode
[ ] A few friends, no explanation: watch where they stall
APPLE
[ ] Bundle ID, version, build number and icon set; a purpose string (why you ask) for every permission
[ ] Encryption answered in the project (ITSAppUsesNonExemptEncryption) so builds skip Missing Compliance
[ ] App Privacy answers cover your own code AND each SDK you've included; privacy manifests (data-use declarations) present
[ ] Privacy policy URL live; with accounts, in-app deletion works and a demo login is ready for App Review
[ ] Marketing notifications only after opt-in, with an in-app way to opt out
MONEY AND DATA
[ ] Products complete, first subscription attached to this version, Restore works
[ ] Price, renewal period and how to cancel shown clearly (rules: the paywalls guide)
[ ] Review prompt after the first win, not on first launch (the App Store guide)
[ ] Events verified on a fresh install; a test crash reached the crash reporter
[ ] Security pass done, spending caps on, no debug menus, paywall skips or test keys left
[ ] TestFlight build used by someone other than you
```

Subscription and auto-renew terms are legally sensitive. Show them clearly, and get your terms and privacy policy checked.

### App icon and wordmark
You need an app icon before you upload a build. Alex Slater makes 2 assets in Figma and keeps both monochrome: the square icon, and a wordmark (the app's name set as a logo) for the top of the app, the way Instagram pairs its camera icon with its name. He thinks people pay more readily for apps that look cared for.
1. **Wordmark:** duplicate the name a few times, give each copy a different font, then narrow down. Fonts carry a mood; he passed on one that felt unserious and settled on a handwritten-style one.
2. **Icon:** work on a 1024 × 1024 canvas. The name scaled up in the middle is quickest, and he says it looks sloppy. Better is one simple picture of what the app does, like Cal AI's apple with scan lines.
3. **Artwork:** he gave ChatGPT a few 3D icon references and asked for a menu being scanned in that style, then fixed one thing per message: flatter and squarer, no phone, no border, not tilted, a flat blue scan line across the full width (red felt too negative for a health app), a PNG with no background. One version came back with a fake background drawn into the PNG, so check the file.
4. **Install:** export the wordmark as SVG, which scales without blurring, export the icon, and tell the agent to make them the logo and the app icon.

He also renamed Menu AI to Menu IQ: everything is called AI now, he says, and some people dislike it. [The design guide](../../benji-plan/references/design-overview.md) covers what makes an icon work; [the App Store guide](../../benji-launch/references/app-store-overview.md) covers store screenshots.

### TestFlight
Upload from Xcode (or Expo's build service) to App Store Connect and invite testers through the TestFlight app, internal testers first. Builds expire after 90 days, so keep a fresh one up. Submission and the store listing are [the App Store guide](../../benji-launch/references/app-store-overview.md).

### After launch: ship every week
- **Steady rhythm.** [@seraleev](https://x.com/seraleev/status/2010013060333769098), who often enters niches that already have leaders, keeps it simple: listen to feedback, ship improvements regularly, use your own app, and at minimum match the leaders on quality.
- **Features as experiments.** Ship the new thing in an optional tab and measure adoption, like that 58% leaderboard.
- **Decide fast.** @carlmonkft posted every day for 2 years, once hitting 30 million views in 2 months, and the app still failed. His lesson: watch download-to-paid, trial start and paywall show rate, and make the call within about 2 weeks. [@maubaron](https://x.com/maubaron/status/2084292214260138473), who tests apps with paid ads, gives each one about a month. @chhddavid's early green light: 25 of 100 downloaders still opening it a week later.
- **Speed is the moat.** @jakecastilloooo says speed is the only moat left, and [@signulll](https://x.com/signulll/status/2102198596120567917) adds that anything clearly valuable now gets copied fast.
- **Prototype constantly.** Jenny Wen, then Claude's head of design, told [@petergyang](https://x.com/petergyang/status/2038260565769068870) that Anthropic now ships features in days, and that Cowork, which people think took 10 days, grew out of a year of prototyping.

I've built 60+ apps. More attempts beat better predictions.
