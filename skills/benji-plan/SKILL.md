---
name: benji-plan
description: Turns a chosen app idea into a version one that ships in about a week - the feature cut, the screens and onboarding flow, a design direction and an app build spec an AI coding agent can follow. Use when the user has an app idea and asks what to build first, wants an app scope, screen list, onboarding flow, app design, a PRD or a build spec.
---

# Plan version one

A plan is finished when a coding agent could build from it without asking what the app is for. Two or three pages, not twenty.

The benji skill (`../benji`) keeps the plan: save each step with `../benji/scripts/project.py` if the user has a project.

Paths and commands here are relative to this skill's folder. Run scripts by their full path, from the user's app folder.

## The steps

1. **Cut to version one** (`s2-mvp-scope`). One person, one promise, one core loop they'd do daily. Must-haves are that loop, onboarding, the paywall and analytics. Everything else goes on the "later" list. Only plan an idea that got a **go** in `benji-idea`; if it never went through that, score it first. Fill in the version one brief in `../benji-build/references/templates-build.md`.
2. **Pick the starting point** (`s2-pick-start`). Compare the core loop with the [starter apps](../benji-build/references/templates.md). A finished app that already does the daily action saves weeks. `../benji-build/scripts/start_app.py readme <folder>` shows its screens, plans and limits before anything is copied. Go custom only for accounts, shared data, a server-side AI feature or Android in version one, and say what that costs in time.
3. **Screens and flow** (`s2-screens`). Every screen: its purpose, what is on it, where it leads. Onboarding ends at the paywall, just after the user has felt the value. Read [design an onboarding that sells](../benji-money/references/paywalls-design-an-onboarding-that-sells.md).
4. **Data** (`s2-data-model`), custom track only: what is stored, where, and what happens offline.
5. **The build spec** (`s2-build-spec`). Copy [assets/build-spec.md](assets/build-spec.md) to `docs/spec.md` in the app folder and fill it in. On a starter app it lists the changes, not the whole app.

## Design

Pick a direction before any screen is built, or every app looks the same. Read [give your AI builder taste](references/design-give-your-ai-builder-taste.md) and fill in the design file from [templates-design](references/templates-design.md): three reference apps and what to take from each, colours for light and dark, type, spacing, motion, words to use and avoid. [Motion house rules](references/rule-motion-house-rules.md) has the numbers for animation and haptics.

References are for learning a pattern. Never reuse another app's name, art, characters, text or screenshots.

## Check before moving on

- The core loop fits in one sentence, and the brief has a "later" list with real things on it.
- Someone who has never seen the idea can say what the app does from the first screen.
- Every feature in the spec has a way to tell it works.
- It's about 40 hours of work from a starter app, or two to four full weeks from scratch, and the user has seen what date that is at their hours a week. Too late? Cut again.

All the design guides are in the [index](references/INDEX.md). Next: `benji-build`.
