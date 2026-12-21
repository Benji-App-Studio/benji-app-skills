# Build your app fast with AI: The build loop: plan, small steps, check on your phone

## The build loop: plan, small steps, check on your phone

### Day 1: a blank app on your iPhone
Prove the pipeline before building anything.
- **SwiftUI:** start a new project in Xcode, choose your team under Signing & Capabilities, plug in the iPhone, switch on Developer Mode when the phone asks, and press Run (Cmd+R).
  *Xcode › File › New › Project: pick iOS and the App template. Screenshot: Apple's Xcode documentation*
  *Signing & Capabilities: tick Automatically manage signing and choose your Team. Screenshot: Apple's Xcode documentation*
  *iPhone › Settings › Privacy & Security › Developer Mode: turn it on and restart when asked. Screenshot: the Expo documentation (MIT licence)*
  *The Xcode toolbar: choose your iPhone as the destination, then press Run. Screenshot: Apple's Xcode documentation*
- **Expo:** create the project and open it in the Expo Go app by scanning the QR code. Once you add in-app purchases or other native libraries, switch to a development build, a custom version of your app with those libraries inside.
- **Both:** set up git (a save history that lets you undo any change) and make your first commit, a saved checkpoint. TestFlight needs a paid Apple Developer account, and enrolling as a company needs a D-U-N-S number (a business ID), so start early.
- **Connect your agent:** in the Codex desktop app, add the project folder under Projects, trust it and start a chat inside that project (Claude Code works on the same folder from the terminal). Save the Xcode project where you'll find it; Alex Slater had to ask ChatGPT where Xcode had put his. He also switches Codex to full access so it stops asking approval for each step. That's faster, but the agent can then run any command in the folder unasked, so commit first and keep secrets out of it.

### Turn the brief into a spec
Don't open with a one-liner like *make me a habit tracker*. The strongest long prompts share a shape: they list the inputs, describe what good looks like, ban what you don't want, flag the traps, and end by making the model ask questions and show a plan before any code. Then edit its answer hard.

**Spec prompt**
```prompt
Help me write the spec for version one of an iPhone app. No code yet.

INPUTS: my brief [paste docs/brief.md]; reference screenshots [attach or read /references]; stack [SwiftUI | Expo], subscriptions [tool], analytics [tool].

FIRST: ask me up to 10 questions about anything unclear, then wait.

THEN write docs/spec.md with:
1. The core loop, one sentence.
2. Every screen in order: purpose, contents, its one main action, where it leads.
3. Onboarding: each step, what it asks, how the answer is used, where the first win happens.
4. Where the paywall sits and what it unlocks (mark the spot; the strategy is mine).
5. Data: what's stored, where (phone or server), what happens offline.
6. Loading, empty, error and success states per screen.
7. Analytics events: name, trigger, properties.
8. Edge cases: permission denied, app closed mid-flow, no network, reinstall, restore purchases.
9. A not-in-version-one list, with reasons.
10. A build order of small steps, each testable on my phone the same day.

RULES: borrow patterns from the references, never branding or assets. Plain words. No features I didn't ask for. Flag anything needing a server, an Apple permission or App Review attention.
```

### Or start from one detailed first-draft prompt
Alex Slater skips the spec. His first message, about 6 minutes of typing, asks for the whole first version at once:
- Superwall for the paywall, and Firebase for data if needed;
- a multi-page onboarding styled on an attached screenshot, opening with the user's pain (for his diet app, brain fog and low energy after junk food) and then the benefits;
- the core feature with its exact output: photograph a restaurant menu, get the 5 healthiest dishes, why each is good, and labels such as high protein;
- a progress screen with a 0–100 score for how clean you ate;
- a hard paywall that nobody gets past without a successful purchase.

He expected 20 to 30 minutes; the build took about 40. The first run hit an error, and after one pasted-screenshot fix it ran: a splash screen, the questionnaire, and a Superwall paywall tied to a product that opened Apple's purchase sheet. The scan itself threw an error until he pasted the message in and asked for a fix. His prompt also asked for an App Store rating just before the paywall, copied from the reference. Be careful with that one: @jakecastilloooo, who recommends a similar mid-flow ask, says Apple has been tightening up on rating requests during onboarding (guides 4 and 5).

Both routes work. One big prompt gives you something to react to within the hour; a spec gives you control as the app grows. If you start big, give the prompt the parts of the spec prompt (inputs, what good looks like, limits), commit the result before changing anything, and use the small-step loop below for every fix after that.

**First-draft prompt**
```prompt
Build version one of an iPhone app in [SwiftUI]. Paywall: [Superwall]. Database: [Firebase], only if a feature needs one.

THE APP: [name] helps [who] [do what].
CORE FEATURE: [input, e.g. a photo of ___] -> [exact output, e.g. top 5 picks, why each fits, short labels].
SECOND SCREEN: [e.g. progress: a 0-100 score for today and this month].
ONBOARDING: several pages styled like the attached screenshot. Open with the problem as the user feels it ([symptoms]), then the benefits of fixing it ([benefits]), then how [name] gets them there. Use the answers later in the app.
PAYWALL: show the [Superwall] paywall at the end of onboarding. Only a successful purchase or trial opens the app.
ACCOUNTS: ask me before you create or change any account. I'll type logins and codes myself.

Ask your questions first. Then build it, run it in the simulator, and list what I should check.
```

### The loop for every feature
1. **Plan.** Ask for a plan, not code (Claude Code has a plan mode for this). It goes in `tasks/todo.md`; strike anything you didn't ask for.
2. **Build one step:** one screen or one behavior.
3. **Prove it:** it builds, the tests pass, and you've used it on your phone.
4. **Commit,** so you can always come back here.
5. **Log the lesson** if you had to correct anything.

When the agent goes off track, halt and plan again instead of pushing on. After 2 failed attempts, roll back to the last commit and start a fresh session with what you learned.

**Feature prompt**
```prompt
Task: [item from tasks/todo.md]. Read docs/spec.md section [x], docs/design.md and [files].
Done when: [what I'll see on my phone, step by step].
Limits: smallest change, no new packages, design.md tokens only, don't touch [files].
Plan first and wait for my OK. Then build, run the build and tests, and tell me how to check it on my phone.
```

Then talk to it like a developer sitting beside you. Short, concrete requests work best:
- Make this screen simpler, with one main button.
- If someone quits mid-onboarding, reopen on the same step.
- This feels like a website; use standard iOS navigation.
- Give me 3 empty-state options, then stop.

For visual fixes, screenshot the screen, mark the problem with a circle, an arrow and a note, and paste it in. Use numbers rather than adjectives, and change one thing per request.

Use the simulator (Cmd+R in Xcode) for quick looks and your phone for the real check. When something breaks, Alex Slater screenshots it (Cmd+Shift+4 on a Mac), pastes it into the chat and asks for a fix; in his build a fix took the agent about 2 minutes.

**Bug-fix prompt**
```prompt
Bug: [what happens]. Expected: [what should happen].
Steps: [1, 2, 3] on [device, iOS version, app version]. Evidence: [error, logs, crash report, screenshot].
Before changing code: give the most likely root cause with your confidence (high, medium, low), 2 other possible causes and how to rule each out, and the smallest real fix. No patch that only hides the symptom.
After I approve: fix it, add a test or check that would have caught it, run the build and tests, tell me how to confirm it on my phone, and add one line to tasks/lessons.md.
If you can't reproduce it, say so and tell me what logging to add.
```

### Skip your own paywall, and run chats side by side
Ask early for a debug-only way in. Alex Slater had the agent add a button at the start of onboarding that jumps straight into the app, so he could work on the real product without paying or answering the questions on every run. Put it inside `#if DEBUG`, so it exists only in debug builds and never in App Store builds, and check before release that it's gone.

While one chat works, open another for a different job. Slater ran several at once in the same project (screen cleanup, the scan fix, the logo, the app icon) and suggests using the waits to study a similar app's marketing and plan your launch. Keep each chat on its own part of the app, because two agents editing one file can undo each other's work. If you code, worktrees make this safer (below).

### The cleanup pass: cut the first draft down
AI first drafts look alike. Alex Slater's had small decorative taglines on every page, purple accents, a purple logo and tabs he didn't need. His fix is subtraction: screenshot every screen, mark what goes, send the list. In his view less is more almost everywhere, and an app is good when a new user knows how to use it without being shown. What changed in his round:
- **Core action first.** At restaurants he used to photograph the menu and ask ChatGPT what fit his goals, so the app now opens on a full-screen camera like Snapchat's, with a button to choose a photo. He attached a Snapchat screen as the reference.
- **Fewer tabs.** Scan is the screen you land on, then progress; the home tab went, and profile became a picture in the progress screen's top corner.
- **One look.** Light mode only, Apple's Liquid Glass tab bar, black instead of purple, and bold Lucide icons on every screen instead of Apple's SF Symbols, which he felt made it look premium.
- **Less text.** Titles, slogans and totals that didn't help the next tap were deleted.

Forcing light mode saves design work in version one; still check the app once on a phone set to dark mode. Record each choice in `docs/design.md` so the next chat keeps it.

**Cleanup prompt**
```prompt
Screenshots of every screen attached; the parts to delete are marked.
1. Delete the marked elements, plus any decorative tagline or text that doesn't help the next tap.
2. Tabs: [core action] first, and the app opens on it; then [other tabs]. Remove the rest.
3. [Core action] opens straight into [e.g. a full-screen camera, like the attached reference], with [a second option, e.g. choose a photo].
4. Look: [light mode only], the system tab bar, main color [black], one icon set ([name]) on every screen. Record these choices in docs/design.md.
5. Change nothing else. List what you removed and how I check it on my phone.
```

### Test the core flow on your own iPhone
The simulator has no camera, so Alex Slater's scan could only be tested on his phone, and he only got there near the end. His first device build failed. He switched Xcode to his personal developer account and it still failed: the bundle ID was taken, which he likens to a taken Instagram username, and a few extra characters fixed it. His first real scan, screen-recorded, failed with an "unauthenticated" error. One prompt fixed it and made the scan start as soon as the photo is taken, behind a processing animation, instead of waiting for another tap.

Then it worked: each dish came back with a score out of 100, pros and cons, and a button to log it. It was slow, so he wrote one more prompt asking for an optimistic update: show the result at once and save to the database in the background. The app then feels instant, and the log is still saved.

The Day 1 step avoids most of this: with a build on your phone before the first feature, account and bundle ID problems surface while the app is empty.

**Speed prompt**
```prompt
These feel slow: [tapping ___ / taking a photo]. Show the result on screen immediately and do any saving in the background. If a save fails, retry, and only tell the user if it keeps failing. What they saved must still be there after they close and reopen the app.
```

### Going faster when you can code
- **Parallel agents:** give each one its own git worktree, an extra working folder of the same repository. The senior engineer in @om_patel5's write-up has his team run 4 to 8 Claude Code sessions at once, a task each.
- **Role pipelines:** the same engineer uses a plugin that runs 5 agents per task (brainstorm, plan, build, review, other checks), with each step written to markdown. Slower, he says, but far better output.
- **Custom subagents:** Codex lets you define a named helper agent in a config file for bounded jobs. Have it show you the diff and validate the config against your installed version first.
- **Loops:** script the tests so failures go straight back to the agent until they pass, instead of prompting and reading every diff by hand.
- **Remote control:** tools like Remodex drive Codex on your Mac from your iPhone.

Whatever your level, don't say yes to every recommendation. Models miss what they can't see, mix up correlation and causation, and jump to conclusions.
