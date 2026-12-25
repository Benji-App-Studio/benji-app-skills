---
name: benji-build
description: Builds the iPhone app - copies one of 30 finished SwiftUI starter apps and makes it the user's own (name, bundle id, colours, icon, copy), or sets up a project from scratch, then builds features in small tested steps to a quality bar. Use when the user wants to start building an app, use a starter app or template, rebrand it, add features, set up a backend or AI feature for an app, or test an app before launch.
---

# Build the app

The benji skill (`../benji`) keeps the plan: save each step with `../benji/scripts/project.py` if the user has a project.

Paths and commands here are relative to this skill's folder. Run scripts by their full path, from the user's app folder.

## 1. Check the computer

```bash
bash ../benji/scripts/doctor.sh build
```

Fix what it calls MISSING, one thing at a time. The user does anything that needs their password or Apple ID.

## 2a. Start from a starter app

30 finished native apps, one per niche, each with onboarding, a paywall, settings and a built-in practice purchase. [The catalogue](references/templates.md) says what each does.

```bash
python3 scripts/start_app.py list                      # every app, with `ready` on those the team ran on a simulator
python3 scripts/start_app.py readme habit-tracker      # its screens, plans and free limits
python3 scripts/start_app.py habit-tracker ~/Apps/tiny-wins \
  --name "Tiny Wins" --bundle com.yourname.tinywins \
  --accent "#336699" --accent-dark "#8FB8E0" \
  --email hi@yourdomain.com --terms yourdomain.com/terms --privacy yourdomain.com/privacy
```

It downloads the app with the user's own GitHub access (starter apps come with the membership), or takes `--from <folder>` if they have a copy. A plan already in the folder (`benji/`, `docs/`) is kept. Then put the folder in git, and follow [make a starter app your own](references/rebrand.md). A renamed template is not an app: the angle, onboarding, copy, icon and art have to be theirs.

Before changing code, read the new folder's `README.md` and `AGENTS.md`. They describe that app's screens, free limits and house rules.

## 2b. Start from scratch

For accounts, shared data, a server-side AI feature or Android in version one. Read [choose your stack](references/build-choose-your-stack.md) and [set up your AI workspace](references/build-set-up-your-ai-workspace.md). If the app is iPhone-only and works offline, start from `base` instead: `start_app.py base <folder> …`.

An AI feature needs its cost checked first (`python3 ../benji/scripts/calc.py aicost`), its key kept on a server and never in the app, and a daily cap per user. See [AI features and what they cost](references/build-ai-features-and-what-they-cost-you.md).

## 3. Build in small steps

For each feature in the spec: plan it in a few lines, build it, check it, commit it, then start the next. [The build loop](references/build-the-build-loop-plan-small-steps-check-on-your-phone.md) has the detail.

- On a starter app run `scripts/check.sh` after every change. It type-checks in seconds without a simulator.
- Never start a feature while the last one is broken.
- Two failed attempts at the same problem: stop, say what you tried and what you now believe, and propose a different way.
- Change what the user sees in `Sources/Config/` first. That's where the onboarding, paywall and plan text live.
- Files added outside Xcode need `xcodegen generate` so the project knows them. After running it, build once and re-run `ship_check.py`.

## 4. Hold it to the bar

[The quality bar](references/quality-bar.md) is the list to check every screen against, then the walk through the whole app. Do it yourself on a simulator if you can drive one, and have the user do it on their own phone.

## 5. Done when

- Someone who has never seen the app gets from first open to the first win without help.
- A practice purchase, a cancel and a restore all behave.
- `python3 ../benji-launch/scripts/ship_check.py <app folder>` has nothing left except the store items (key, icon, links) you're about to do.

All the build guides are in the [index](references/INDEX.md). Next: `benji-money`, then `benji-launch`.
