# Build your app fast with AI

Go from an idea to a working build on your iPhone, then to a version ready for App Review, using AI coding tools.

## The short version
- Scope before you open a tool: one person, one problem, one core loop, plus onboarding, a paywall, analytics and crash reporting. Everything else waits.
- Pick a stack you can debug and keep it. SwiftUI for iPhone-only apps that lean on Apple features; React Native with Expo if you know JavaScript or want Android later. Add a backend only when a feature needs one.
- Before any feature, give your agent context: a brief, a spec, a design file and a short rules file.
- Work in small loops: plan, build one step, check it on your phone, save a checkpoint, log the lesson.
- Or start with one detailed prompt for a rough whole app, then switch to small loops. [Alex Slater](https://www.youtube.com/watch?v=FvY8RZHTwTU&t=2943s) got onboarding, a paywall tied to a real product and the core screen from a 6-minute prompt in about 40 minutes; cutting it down, fixing from screenshots and testing on a real iPhone came after.
- Wire subscriptions and analytics in week one, and check every event on a fresh install. A mis-set flag once showed [@rossark0](https://x.com/rossark0/status/2057516201975197984) 80% paywall conversion; the real rate was about 6.5%.
- AI features cost money per use. Keep keys on a server, cap usage and spending, and use the cheapest model that passes your tests.
- Before real users, do a security pass (no keys in the app, checks on the server, database rules on) and a polish pass where you try to break the app on an old iPhone.
- Get a TestFlight build (Apple's beta app) to testers in about a week, then ship weekly and let the numbers decide within weeks.
