# Build your app fast with AI: Mistakes to avoid; Do this week

## Mistakes to avoid
- **Features before the loop works.** Each extra feature delays the one test that matters. Finish the loop, onboarding, paywall and analytics, and park the rest.
- **One-line prompts.** They give the model almost nothing. Write the brief, generate a spec, then edit it.
- **Switching stacks mid-build.** You lose days and the agent loses context. Decide early, then commit.
- **Keys inside the app.** Anyone can extract them and spend your money. Call paid services from a server, with rate limits and caps.
- **A server that trusts the app.** Users can grant themselves premium or read other people's data. Check on the server and switch on database rules.
- **Subscriptions left to the end.** Agreements, banking and sandbox quirks take days. Do them in week one.
- **Unverified numbers.** One bad flag turned 6.5% into 80%. Walk a fresh install and watch every event.
- **Testing only on your own new phone.** Heavy work can break onboarding on older devices. Borrow one, and slice analytics by device model.
- **Endless sessions and no commits.** Quality drops as context fills. Use one task per session and commit after each working step.
- **Accepting every AI suggestion,** including packages that don't exist. Ask for confidence levels and check.
- **Shipping the AI's default look.** Purple accents, filler taglines and extra tabs give away a first draft. Do a cleanup pass that deletes everything that isn't the core action.
- **Meeting your real iPhone only at the end.** The simulator has no camera, so camera features go untested there. Alex Slater's first device builds needed an account switch and a new bundle ID, and his first real scan failed with a new error. Put a build on your phone on day 1.
- **Charging for a core feature that doesn't work.** Paying users who hit it feel scammed and say so on Reddit and in reviews. Prove the core flow on a real phone before the paywall goes live.
- **Weeks of polish before anyone sees it, or years nursing a dying app.** Alex Slater's friend spent days, maybe weeks, on notification reliability before launch. Ship in about a week and decide from data within weeks.

## Do this week
1. Fill in the version one brief and screenshot 5 to 10 reference apps into `/references`.
2. Pick SwiftUI or Expo, get a blank app running on your iPhone, commit it to git and open the folder in your agent.
3. Create your rules file, `docs/design.md` and `tasks/lessons.md` from the starters, then run the spec prompt and edit `docs/spec.md` until you'd hand it to a developer.
4. Build the core loop: start from the spec or the first-draft prompt, add a debug-only skip past onboarding and the paywall, then work in small steps with the feature prompt, checking each step on your phone and committing after each one.
5. Finish the App Store Connect agreement, tax and banking, create your products, and complete one sandbox purchase and restore.
6. Add the analytics events and a crash reporter, then confirm every event on a fresh install.
7. Run the security checklist and the attack-my-app prompt, set spending caps, work through the pre-release checklist and send a TestFlight build to a few people.
8. Do one cleanup pass from screenshots, make a monochrome icon and wordmark, and screen-record the core flow on your own iPhone.
