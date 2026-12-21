# Benji's app skills

Install this once and your AI coding tool knows how to take you from "I want to make an app" to an app on the App Store that earns, using Benji's method. You talk to it in plain words. It does the work, asks you for the decisions, and saves your progress in your app's folder.

## Install

You need a Mac and [Claude Code](https://code.claude.com/docs/en/setup) (or Codex). To build the app itself you also need Xcode 26, free in the Mac App Store.

1. Download this folder and unzip it.
2. Open **Terminal** (press Cmd + Space, type Terminal, press Return).
3. Type `cd ` with a space after it, drag the folder onto the Terminal window, and press Return.
4. Paste this and press Return:

```bash
./install.sh
```

That sets it up for Claude Code, and for Codex if you have it. Start a new session in an empty folder for your app and say:

> Use Benji to help me build an app.

To update, download the new version and do the same again. Your apps and plans aren't touched. `./install.sh --uninstall` removes it.

<details>
<summary>Other ways to install</summary>

- **As a Claude Code plugin:** in Claude Code run `/plugin marketplace add <this folder or its GitHub address>`, then `/plugin install benji@benji`.
- **With the skills installer:** `npx skills add <this folder or its GitHub address>`. Choose all eight.
- **Without a terminal (the Claude app or website):** upload [benji.zip](benji.zip) where you add skills in Claude's settings. Code execution must be on. Planning, scoring, pricing, writing and reading numbers work there. Building an app needs a coding tool on a Mac.
- **Another tool that reads skills from a folder:** copy everything inside `skills/` into it. Keep all eight together, because they use each other.

</details>

## What you can ask for

| Say | You get |
|---|---|
| "Help me find an app idea" | Ideas people already pay for, scored out of 20, with real competitors, their prices and reviews |
| "Is this idea any good?" | A score, the weakest line, and a plain go, test first or drop |
| "Plan my app" | A version one you can ship in about a week, the screens, and a spec your AI can build from |
| "Start me from a finished app" | One of 30 finished iPhone apps copied, renamed, recoloured and checked, ready to change |
| "What should I charge?" | Plans, prices and a paywall, then the subscriptions created and connected |
| "Is my app ready to submit?" | A check of your app's folder for what gets apps rejected, then the upload and the review |
| "Get me downloads" | Video hooks and scripts, creator deals with a price ceiling, a first ad test with a stop rule |
| "Here are my numbers" | The one step that's leaking, the fix, and the date to look again |

Or say "what's next?" and it carries on from where you stopped.

## What's inside

Eight skills. The first one works out where you are and brings in the others.

| Skill | What it does |
|---|---|
| `benji` | Finds your step, keeps your plan, runs the calculators |
| `benji-idea` | Ideas, scoring, competitors, go or drop |
| `benji-plan` | Version one, screens, design direction, build spec |
| `benji-build` | Starter apps, building in small steps, quality bar |
| `benji-money` | Prices, paywall, subscriptions, RevenueCat, Superwall |
| `benji-launch` | App Store setup, listing, submission check, upload, review |
| `benji-grow` | Free videos, creators, ads |
| `benji-numbers` | Funnel, unit economics, weekly review, kill or scale |

Behind them: 160 guides, decision rules with their thresholds and sources, 27 steps from idea to weekly review, ten calculators, and scripts that look up competitors, start an app from a template and check it before you submit.

**What makes it different from asking an AI:** it has rules that say no. It parks an idea without proof of payment, stops an ad at a number written down before launch, and flags an app that would give Pro away free or shows made-up reviews before you submit it. It also remembers: everything decided is in `benji/PLAN.md` in your app's folder.

## What it won't do

- **Your accounts are yours.** You need an Apple Developer membership (99 USD a year), and a RevenueCat account to sell subscriptions. You sign in, accept agreements and make the keys. It never asks for a password or a secret key.
- **It asks first** before creating store products, uploading, submitting, messaging anyone or spending money.
- **It doesn't promise results.** Benchmarks come from other founders and say who. Unknown numbers stay unknown.
- **The starter apps come with your membership** and download with your own GitHub access. They aren't in this folder.

Members only. See [LICENSE.md](LICENSE.md).
