# Templates: Build your app fast with AI

## Build your app fast with AI

#### Version one brief (Template)

```
APP: [name]            FOR: [one specific person]
PROMISE: [one outcome, in their words]
CORE LOOP: [trigger] -> [action] -> [reward] -> [reason to return]
FIRST WIN: [what they get in session one, and how fast]
REASON TO RETURN TOMORROW: [streak / reminder / widget / plan / new content]
WHAT THEY PAY FOR: [the part behind the paywall]
IN VERSION ONE: [list]
LATER, AND WHY: [list]
REFERENCE APPS (screens in /references): [list]
FIRST TESTFLIGHT BUILD BY: [date]
```

#### Rules file starter (CLAUDE.md or AGENTS.md) (Template)

```
# [App name]: [what it does, for whom]

## Stack
App: [SwiftUI | Expo + TypeScript]. Subscriptions: [tool]. Analytics: [tool]. Crashes: [tool]. Backend: [none | Supabase | Firebase | own].

## Commands
Run: [ ]  Build: [ ]  Test: [ ]  Lint: [ ]

## How we work
- First read docs/brief.md, docs/spec.md, docs/design.md, docs/events.md and tasks/lessons.md.
- Bigger than a small fix? Write a checkbox plan in tasks/todo.md and wait for my OK.
- One task at a time, the smallest change that works, unrelated files untouched.
- Failed twice? Stop, say what you tried, propose a new plan.
- Done = it builds, tests pass, and you've told me how to check it on my phone.
- When I correct you, add a one-line rule to tasks/lessons.md.
- Say when you're unsure, and rate each diagnosis high, medium or low confidence.

## Never
- Secrets or API keys in app code (server or gitignored .env only).
- New packages without asking; confirm they exist and are maintained.
- Trusting the app about premium status for server features.
- Renaming analytics events without updating docs/events.md.
- Deleting files or data, or running database migrations, without asking.

## Design
Only tokens and components from docs/design.md. Every screen handles loading, empty, error, success and offline.
```

#### design.md starter (Template)

```
# design.md: [App name]. Read before building any UI. Choices come from the design guide.
FEEL: [3 words] + [1 reference app and what to take from it]
COLORS: background, surface, text.primary, text.secondary, accent, success, danger (light + dark)
TYPE: display, title, body, caption (font, size, weight, line height)
SPACING: space.1 to space.6 = [values]    RADIUS: small, medium, large = [values]
MOTION: duration.fast, duration.normal, one standard curve, a spring for drags
COMPONENTS: PrimaryButton (idle, pressed, loading, disabled), Card, Streak, Paywall layout
RULES: one main action per screen; loading, empty and error states on every list; support large text and Reduce Motion
DON'T: no values outside this file; no custom versions of standard controls unless listed here
```

#### Spec prompt (Prompt)

```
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

#### First-draft prompt (Prompt)

```
Build version one of an iPhone app in [SwiftUI]. Paywall: [Superwall]. Database: [Firebase], only if a feature needs one.

THE APP: [name] helps [who] [do what].
CORE FEATURE: [input, e.g. a photo of ___] -> [exact output, e.g. top 5 picks, why each fits, short labels].
SECOND SCREEN: [e.g. progress: a 0-100 score for today and this month].
ONBOARDING: several pages styled like the attached screenshot. Open with the problem as the user feels it ([symptoms]), then the benefits of fixing it ([benefits]), then how [name] gets them there. Use the answers later in the app.
PAYWALL: show the [Superwall] paywall at the end of onboarding. Only a successful purchase or trial opens the app.
ACCOUNTS: ask me before you create or change any account. I'll type logins and codes myself.

Ask your questions first. Then build it, run it in the simulator, and list what I should check.
```

#### Feature prompt (Prompt)

```
Task: [item from tasks/todo.md]. Read docs/spec.md section [x], docs/design.md and [files].
Done when: [what I'll see on my phone, step by step].
Limits: smallest change, no new packages, design.md tokens only, don't touch [files].
Plan first and wait for my OK. Then build, run the build and tests, and tell me how to check it on my phone.
```

#### Bug-fix prompt (Prompt)

```
Bug: [what happens]. Expected: [what should happen].
Steps: [1, 2, 3] on [device, iOS version, app version]. Evidence: [error, logs, crash report, screenshot].
Before changing code: give the most likely root cause with your confidence (high, medium, low), 2 other possible causes and how to rule each out, and the smallest real fix. No patch that only hides the symptom.
After I approve: fix it, add a test or check that would have caught it, run the build and tests, tell me how to confirm it on my phone, and add one line to tasks/lessons.md.
If you can't reproduce it, say so and tell me what logging to add.
```

#### Cleanup prompt (Prompt)

```
Screenshots of every screen attached; the parts to delete are marked.
1. Delete the marked elements, plus any decorative tagline or text that doesn't help the next tap.
2. Tabs: [core action] first, and the app opens on it; then [other tabs]. Remove the rest.
3. [Core action] opens straight into [e.g. a full-screen camera, like the attached reference], with [a second option, e.g. choose a photo].
4. Look: [light mode only], the system tab bar, main color [black], one icon set ([name]) on every screen. Record these choices in docs/design.md.
5. Change nothing else. List what you removed and how I check it on my phone.
```

#### Speed prompt (Prompt)

```
These feel slow: [tapping ___ / taking a photo]. Show the result on screen immediately and do any saving in the background. If a save fails, retry, and only tell the user if it keeps failing. What they saved must still be there after they close and reopen the app.
```

#### Event plan (docs/events.md) (Template)

```
EVENT            FIRES WHEN                              PROPERTIES
first_open       first launch                            app_version, device_model, os_version, country, source
onboarding_step  each onboarding screen                  step_number, step_name
onboarding_done  onboarding finished                     seconds_taken
first_win        first result shown                      seconds_since_install
paywall_view     paywall shown                           placement
trial_start      trial begins (from subscription tool)   product_id
purchase         first charge (from subscription tool)   product_id, price, currency
core_action      loop action completed                   count_today
share            result shared or screenshotted          screen
push_permission  notification prompt answered            granted
error_shown      error displayed                         screen, error_code
```

#### AI cost worksheet (Template)

```
FEATURE: [ ]   MODEL: [ ]   COST PER USE (provider dashboard): $[ ]
USES PER ACTIVE USER PER DAY: [ ] x ACTIVE DAYS PER MONTH: [ ] = MONTHLY AI COST PER USER: $[ ]
FREE USES ALLOWED: [ ] -> MONTHLY COST OF FREE USERS: $[ ]
NET PRICE PER SUBSCRIBER PER MONTH (after the 15% or 30% store fee): $[ ]
AI COST AS % OF NET: [ ]%   PER-USER DAILY CAP: [ ]   PROVIDER SPENDING CAP: $[ ] a month
CHEAPER FALLBACK: [smaller model / on-device / cached answer]
```

#### Security pass before real users (Checklist)

```
SECRETS
[ ] No API keys or secrets in the app (anything in it can be extracted); .env gitignored from the first commit
[ ] Every key ever pushed to GitHub replaced; secrets kept outside the agent's working folder
SERVER AND DATA
[ ] The server validates every request and checks who is calling on every route
[ ] Ownership tested: user A can't read or change user B's data
[ ] Row Level Security on every table (Supabase) or security rules written (Firebase)
[ ] Queries built with parameters, never pasted-together text
[ ] Uploads checked for type and size; file storage private by default
[ ] Sessions and tokens expire; sign-in handled by a real auth provider
MONEY AND COSTS
[ ] Webhooks verified by signature; premium checked on the server for server features
[ ] Rate limits on sign-up, login, password reset and every AI endpoint; hard spending caps everywhere
AI FEATURES
[ ] Prompt-injection protection; no unlimited tool, query or action access for the model
CODE AND LOGS
[ ] Every package the AI added really exists, is maintained and passes an audit (npm audit or similar)
[ ] No stack traces or raw errors shown to users; no secrets or personal data in logs
[ ] Backups on, and one restore actually tested
WEBSITE OR WEB DASHBOARD
[ ] HTTPS forced everywhere (HSTS), API access limited to your domains (CORS), secure cookies, protection against forged requests (CSRF), security headers, input cleaned before display
```

#### Attack-my-app prompt (Prompt)

```
Act as a security reviewer trying to break this app. Read the code, docs/spec.md and the backend rules.
List every way someone could read or change another user's data, get premium free, run up my AI bill or find a secret, ranked by damage and likelihood. For each one: file and line, how you'd exploit it, the smallest fix.
Check keys in the app, auth on every route, row-level rules, webhook signatures, rate limits, spending caps, prompt injection, and packages that don't exist or look abandoned.
Don't fix anything yet. Give me the list and wait.
```

#### Pre-release checklist (build side) (Checklist)

```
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

#### Feedback log and weekly pick (Template)

```
FEEDBACK LOG (one row each)
Date | Source: [cancel reason / review / support / in-app question / comments / drop-off] | Who: [payer / trial / free] | Their exact words | Type: [bug / confusing / request / price] | Number it touches

IN-APP QUESTION (after the first win, shown once)
"What nearly stopped you from getting here?" [optional text box] · logged with [payer / trial / free]

WEEKLY PICK · week of [date]
Broken number: [paywall rate / trial to paid / day-7 use / renewals] · now [ ] · target [ ]
Candidates (only rows that touch it):
1. [item] · users a week [ ] × impact [1–3] ÷ days to ship [ ] = [score]
2. [item] · users a week [ ] × impact [1–3] ÷ days to ship [ ] = [score]
3. [item] · users a week [ ] × impact [1–3] ÷ days to ship [ ] = [score]
Shipping by Friday: [top 1–2]
Later tab: [everything else]
Payment blockers fixed today: [paywall / restore / sign-in / crash on launch]

RELEASE CHECK
[ ] Fresh install on a real iPhone: onboarding, paywall, sandbox purchase, restore
[ ] Phased release on
[ ] Risky change behind a remote switch
[ ] 48 hours later: crash-free users [ ]% (pause under 99%) · paywall rate [ ] · trial starts [ ]
```
