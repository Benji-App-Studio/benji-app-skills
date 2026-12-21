# Build spec: <App name>

Status: draft. Owner: <name>. Last changed: <date>.

## 1. The app in one breath

- **For:** <one kind of person, in one situation>
- **Promise:** <what is different for them after a week>
- **Core loop:** <the one thing they do each day, start to finish>
- **First win:** <what they feel or see in the first two minutes>
- **They pay for:** <what is behind the paywall, and why it's worth it>

## 2. Starting point

- **Track:** starter app `<folder>` | `base` | custom
- **Platform and stack:** <iPhone, iOS 26, SwiftUI, SwiftData | other, and why>
- **Works offline:** yes / no. **Accounts:** none / <why they're needed in version one>
- **What leaves the phone:** nothing / <each thing, and the service it goes to>

## 3. Screens

On a starter app, list every existing screen and mark it keep, change or remove. Add new ones at the end.

| Screen | Purpose | What's on it | Leads to | Keep / change / remove / new |
|---|---|---|---|---|
| | | | | |

## 4. Onboarding, in order

| # | Question or message | Why we ask | Where the answer is used later |
|---|---|---|---|
| | | | |

An answer that is never used later is a question to delete.

## 5. Features

Repeat this block for each one, in the order they'll be built.

### 5.x <Feature>

- **The user can:** <one sentence>
- **Done when:**
  - [ ] <something you can see or do>
  - [ ] Empty, loading and error states are designed
  - [ ] It works with large text, VoiceOver and dark mode
- **How to test it:** <steps a person can follow in under a minute>
- **Free or paid:** <and the free limit, if there is one>

## 6. Data

| What | Fields | Stored where | Deleted how |
|---|---|---|---|
| | | | |

## 7. Paywall and plans

- **Type:** hard (no way past) / soft (can be closed; free version is <what>)
- **Shown:** <after which step, and which taps open it later>
- **Plans:** <weekly price>, <yearly price, preselected>. Trial: <none / days, and on which plan>
- **Entitlement and packages:** `pro`; <package ids>

## 8. Events to measure

| Event | When it fires | Properties | Which decision it helps |
|---|---|---|---|
| onboarding_step | each step shown | step number, step name | where people leave |
| paywall_shown | the paywall appears | place | onboarding ratio |
| purchase | the store confirms | plan, trial | paywall ratio |
| <core action> | it's completed | | whether people come back |

## 9. Look and words

- **Direction:** <three words, and the design file>
- **Never:** <the things that would make it look like every other app>

## 10. Not in version one

- <feature>: <what we'd need to see before building it>

## 11. Open questions

- [ ] <question>, decided by <who> before <date>
