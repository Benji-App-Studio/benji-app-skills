# Build your app fast with AI: Set up your AI workspace

## Set up your AI workspace

### Pick one main tool
- **Claude Code:** Anthropic's coding agent. It works in your terminal, edits the project, runs commands and reads `CLAUDE.md` at the start of every session.
- **Codex:** OpenAI's agent, as a command-line tool and a desktop app. [@PrajwalTomar_](https://x.com/PrajwalTomar_/status/2051701724617003061), who runs an agency, describes the desktop app building the app, screenshotting it, checking the layout with vision and fixing it. Alex Slater builds in the desktop app; he used Claude a lot before and switched because Codex feels faster to him.
- **Cursor:** an AI code editor with chat beside your code. @aureliuscajigas does much of his work in it.
- **App builders** such as Rork and Shipper: describe the app in chat and get a running build without a developer setup.

You're the director in every case. The tool types; you decide what users see first, what to cut and what feels off. [@om_patel5](https://x.com/om_patel5/status/2040690741198889104) describes a senior engineer, shipping code since the early web days, who now spends his time on detailed prompts, planning and review rather than typing. Learn one main builder well, and use a second model as a reviewer.

Alex Slater goes further: he says you never have to look at the code. He opens Xcode only to run the app and asks the agent for everything else, even swapping the app icon. You can work that way, but you still own what ships: if you don't read code, lean harder on a reviewer model, the security pass and the money-path tests.

### The files that make AI good at your app
@froessell couldn't get AI to match his product until he had Claude Code write one markdown file describing the design system, which every AI tool then read first. Set these up before your first feature:

| File | Contents | Written by |
|---|---|---|
| `docs/brief.md` | the version one brief | you |
| `docs/spec.md` | screens, data, rules, edge cases | AI drafts, you edit |
| `docs/design.md` | colors, type, spacing, components as named tokens | AI drafts from references, you approve |
| `docs/events.md` | analytics event plan | AI drafts, you approve |
| `CLAUDE.md` / `AGENTS.md` | stack, commands, how you work, never list | you, kept short |
| `tasks/todo.md`, `tasks/lessons.md` | current plan as checkboxes; mistakes turned into rules | the agent |

Codex reads `AGENTS.md` and Cursor has its own project rules, so keep one master file and point the others to it. Design tokens are named values, like `color.accent`, that every screen reuses. [@kvnkld](https://x.com/kvnkld/status/2066863634949779464), a UI designer known for polished components, says one instruction removes most of the generic AI look: use only your tokens, with no one-off values. Choosing colors and fonts is [the design guide](../../benji-plan/references/design-overview.md); design.md just records the choices.

### Keep the rules file short
[@trq212](https://x.com/trq212/status/2080710971228918066), who works on Claude Code at Anthropic, says the team removed about 80% of the tool's own system prompt for its newest models. Take the hint: spend your lines on what the model can't guess, and grow the file from real mistakes. Each time you correct the agent, have it add one line to `tasks/lessons.md`.

**Rules file starter (CLAUDE.md or AGENTS.md)**
```text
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

**design.md starter**
```text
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

### Docs, skills, hooks and fresh sessions
- **Docs:** agents guess at APIs (the interfaces code uses to call a library or service) they don't know. A docs connector such as context7 feeds them current documentation.
- **Skills:** saved, named instructions the agent can run. Anything you've asked for 2 or 3 times becomes one: add an analytics event, prepare a TestFlight build, run the security pass.
- **Hooks:** small scripts that run automatically, for example formatting or tests after each edit.
- **Subagents:** helpers with their own working memory for research and exploring the code, so your main session stays focused.
- **Computer use:** the agent operates your Mac's screen, mouse and browser for jobs outside the code. Alex Slater had Codex set up Firebase and Superwall this way with his existing accounts, in the browser he named. It stopped to ask which accounts and for a verification code. Type passwords and codes yourself, and check every setting it changed.
- **Fresh sessions:** quality drops as the context (everything the model is holding in mind) fills up. Use one task per session; the plan lives in `tasks/todo.md`.

### Skills and repos worth installing
A skill is a folder of instructions your agent loads when a task needs it. These are the ones worth installing first. Most install with one command from their README, often `npx skills add owner/repo`, or by copying the folder into `.claude/skills/`. A skill can tell your agent to run commands, so read it before you install it.

**Building**
- [mattpocock/skills](https://github.com/mattpocock/skills): Matt Pocock's own engineering skills, taken straight from his agents folder. Good models for writing your own.
- [i-have-adhd](https://github.com/ayghri/i-have-adhd): makes the agent put the answer first instead of burying it in a wall of text.
- [show-me](https://github.com/humanlayer/skills/blob/main/plugins/show-me/skills/show-me/SKILL.md) from HumanLayer: say "show me" and the agent explains the topic with a small diagram, a code sketch or a quick HTML page.
- [serve-sim](https://github.com/EvanBacon/serve-sim): Evan Bacon's tool that serves Apple simulators, so your agent can see and use the app it's building.
- [Expo's agent skills](https://docs.expo.dev/skills/): Expo's own skills that help your agent build, ship and debug Expo and React Native apps.
- [yichen-agent-memory](https://github.com/mcncarl/yichen-skills/tree/main/yichen-agent-memory): a shared memory vault that several agents can read and update. The docs are in Chinese, and the license allows personal, non-commercial use only.

**Design**
- [emilkowalski/skills](https://github.com/emilkowalski/skills): Emil Kowalski's skills for designers and engineers, from animation to interface polish.
- [ibelick/ui-skills](https://github.com/ibelick/ui-skills) and its directory [ui-skills.com](https://www.ui-skills.com/): design-engineering skills for accessibility, motion and interface quality.
- [awesome-design-md](https://github.com/VoltAgent/awesome-design-md): DESIGN.md files based on well-known brands' design systems. Drop one into your project and the agent builds UI that matches it, like the design file above.
- [liquid-glass-screens](https://github.com/Appllama/liquid-glass-screens): sample welcome screens in Apple's liquid-glass style, with floating stickers and swipeable animations. It's GPL-3.0, so borrow ideas, not code, for a paid app.
- [@nizamdesign's editorial design system for finance software](https://x.com/nizamdesign/status/2105758148153733339): a reference for pills, type and color when you want a polished, data-heavy look.

**The App Store**
- [Greenlight](https://github.com/RevylAI/greenlight): checks your code, privacy manifest and build against the App Store and Google Play review rules before you submit. It runs offline, with no account.
- [App Store Connect CLI](https://github.com/rorkai/App-Store-Connect-CLI): lets your agent handle TestFlight, builds, submissions, screenshots and subscriptions from the command line.
- [app-store-screenshots](https://github.com/ParthJadhav/app-store-screenshots): [@ParthJadhav8](https://x.com/ParthJadhav8/status/2103773920797335779)'s free skill that makes App Store screenshots in several styles, or in your app's own style.

**Paywalls**
- [Superwall's agent skills](https://superwall.com/features/skills): give your agent Superwall's docs, API access and control of the paywall editor. `npx superwall integrate` sets up the SDK in one command.

**Video and ads**
- [rea-video](https://github.com/JuneYaooo/rea-video): takes any video apart one shot at a time, says whether each shot was filmed, AI-made or coded, shows how the captions, cuts and audio were done, and plans a remake.
- [motion-video-kit](https://github.com/echris6/motion-video-kit): a Claude Code skill kit for polished promo videos, with a built-in critic pass and a quality bar.
- [Higgsfield's MCP and skills](https://higgsfield.ai/creator-hub/help-center/integrations/how-do-i-connect-higgsfield-to-ai-agent): generate images and videos from Claude, paid with your Higgsfield credits (needs a paid plan).
- [Foreplay's ad library MCP](https://www.foreplay.co/post/ad-library-mcp) and [Gethookd's MCP](https://www.gethookd.ai/mcp/): search winning ads from inside your agent. [@FedotOff90](https://x.com/FedotOff90/status/2094854572623675832) says he found 6 advertorial landing page types with Gethookd's in 5 minutes.
- [@rareZuhair's local influencer factory](https://x.com/rareZuhair/status/2099929225683972134): an article on DaVinci MCP, Astra and skills for making hook-and-reaction UGC videos in bulk.
- [@qwertyu_alex's AI singing ads tutorial](https://x.com/qwertyu_alex/status/2107127346130252192): the full walkthrough, with the prompts and skill files free in the replies.
- [@stavinchuk's one-link UGC ad skill](https://x.com/stavinchuk/status/2109578124144918596): one custom skill writes the copy, casts AI actors, storyboards, generates and edits from a single product link. Worth copying as a pattern.

Label AI-generated people as AI wherever the platform requires it.
