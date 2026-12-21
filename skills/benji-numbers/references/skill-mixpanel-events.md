# Plan, wire and check Mixpanel events for onboarding and the paywall

This is a procedure for the user's coding agent. The goal is a short list of events that answers the questions
that matter in the first months: where do new users drop out of onboarding, how many reach the paywall, how many
start a trial, how many pay, and do they come back for the core action.

The SDK calls were checked against the Mixpanel Swift SDK reference and, for Expo or React Native, the
mixpanel-react-native reference (December 2026). No Mixpanel CLI is involved.

## Rules for the agent

- The **project token** is not a secret: it ships inside the app and only allows sending events. It can live in the
  app's config or in the project's context file. Still let the user copy it from Mixpanel's project settings.
- Anything else from Mixpanel (service account secrets, API secrets) is a secret: never ask for it in chat, never
  print or commit it.
- **No personal data in events or properties**: no names, emails, phone numbers, free-text answers or health
  details. Identify users by an opaque ID (for example the backend's user UUID). Update the App Store privacy
  label to match what you collect.
- **STOP** before: creating the Mixpanel project (account change), enabling Mixpanel's MCP server in organization
  settings, and saving or sharing boards on the user's account.
- Wire **one event at a time** and verify it before the next. Batch wiring hides bugs.

## Step 1: write the event plan first

Agree the plan with the user before touching code, and save it in the repo (for example
`docs/analytics-plan.md`). Naming rules:

- `snake_case`, object then action in the past tense: `paywall_viewed`, `trial_started`.
- Name the moment, not the screen file.
- Use **properties** for variants: one `paywall_viewed` with `placement: "onboarding_complete"`, not
  `onboarding_paywall_viewed` plus `settings_paywall_viewed`.
- Few events, chosen on purpose. About twelve is plenty to start.

A starting plan for a subscription app:

| Event | When | Properties |
|---|---|---|
| `app_opened` | every launch | `first_open` (bool) |
| `onboarding_started` | first onboarding screen shown | |
| `question_answered` | each onboarding answer | `step` (int), `question` (id), `answer` (option id) |
| `onboarding_completed` | last onboarding step done | `duration_seconds` |
| `personalization_viewed` | the "your plan" or result screen | |
| `paywall_viewed` | paywall appears | `placement`, `paywall_name` |
| `paywall_dismissed` | closed without buying | `placement` |
| `trial_started` | trial purchase succeeded | `plan` |
| `purchase_completed` | paid purchase succeeded | `plan`, `price_tier` |
| `restore_completed` | restore succeeded | |
| `CORE_ACTION_completed` | the app's main action, named specifically (`habit_checked`, `workout_logged`) | anything that helps segment |

Answers that describe the user (goal, experience level) also become **user profile properties**, so every later
event can be split by them. Keep answer values as short option IDs, never free text.

## Step 2: project and token

**STOP.** The user creates (or picks) the Mixpanel project in their own browser:

- Pick the **data residency** (US, EU or India) at creation. It cannot be changed later, and the SDK must send to
  the matching server.
- Optional: a separate development project, or mark development traffic with a super property (step 3), so test
  events never pollute real numbers.
- The user puts the project token into the app config.

## Step 3: install and initialize

**Swift (iOS):** add the package `https://github.com/mixpanel/mixpanel-swift` with Swift Package Manager.
Initialize **once** at launch, inside a small wrapper so the rest of the app never calls Mixpanel directly:

```swift
import Mixpanel

enum Analytics {
  static func start() {
    let options = MixpanelOptions(token: "PROJECT_TOKEN", trackAutomaticEvents: false)
    // EU projects: MixpanelOptions(token: "PROJECT_TOKEN", serverURL: "https://api-eu.mixpanel.com")
    let mp = Mixpanel.initialize(options: options)
    #if DEBUG
    mp.registerSuperProperties(["debug": true])
    #endif
  }

  static func track(_ event: String, _ props: Properties = [:]) {
    Mixpanel.mainInstance().track(event: event, properties: props)
  }

  static func identify(_ userId: String) {
    Mixpanel.mainInstance().identify(distinctId: userId)
  }
}
```

**Expo / React Native:** install `mixpanel-react-native`. In Expo Go or other JavaScript-only setups, construct it
with `useNative` set to false (it then stores events with AsyncStorage, which must be installed):

```ts
import { Mixpanel } from 'mixpanel-react-native';

const trackAutomaticEvents = false;
const useNative = false; // true in a development build with native modules
export const mixpanel = new Mixpanel('PROJECT_TOKEN', trackAutomaticEvents, useNative);

export async function startAnalytics() {
  // arguments: opt out by default, super properties, server URL
  await mixpanel.init(false, __DEV__ ? { debug: true } : {}, 'https://api.mixpanel.com');
  // EU: 'https://api-eu.mixpanel.com', India: 'https://api-in.mixpanel.com'
}
```

Call `startAnalytics()` once when the app starts.

Then send one `connection_test` event from a debug button or launch, and ask the user to check it appears
in Mixpanel's live events view. Events are batched and sent about once a minute, so wait a moment.

**Check:** `connection_test` arrives with `debug: true`. Remove the test call afterwards.

## Step 4: identify

Call `identify` with the opaque user ID right after sign-in (or account creation), and only then. Before sign-in,
Mixpanel tracks the device anonymously and links the history on identify. Never identify with an email.

## Step 5: wire the events, one at a time

For each event in the plan:

1. Find the exact place in code where the moment happens (the success callback, not the button tap, for purchases).
2. Add `Analytics.track(...)` with the planned properties.
3. Run the app, trigger it once, and check it arrives with the right properties.
4. Tick it in the plan and note the file and function where it fires.

Keep a table like this in the plan, updated as you go:

| Event | File and function | Verified |
|---|---|---|
| `paywall_viewed` | `PaywallView.onAppear` | yes |

Common bugs to look for while verifying:

- **Double firing**: tracking in a view's render or `onAppear` that runs more than once. Track on the state change
  instead, or guard it.
- **Optional wrappers**: Swift values arriving as `Optional("yearly")`. Unwrap before sending.
- **Wrong moment**: `purchase_completed` fired on tap even when the purchase is cancelled.
- **Debug pollution**: debug events counted in real reports. Filter `debug` out of every saved report.

If the user enabled Mixpanel's MCP server (`claude mcp add --transport http mixpanel https://mcp.mixpanel.com/mcp`,
then authenticate through `/mcp`; it must also be enabled in Mixpanel's organization settings), you can query the
last events yourself instead of asking the user to look. Report each event as arrived, missing, or arrived with
wrong properties.

## Step 6: the funnels

Build these with the user in Mixpanel (or through the MCP server, after a yes for saving):

1. **Onboarding to purchase:** `onboarding_started` → `onboarding_completed` → `paywall_viewed` → `trial_started` →
   `purchase_completed`, within 7 days, excluding `debug`.
2. **Question drop-off:** `question_answered` broken down by `step`, to see which question loses people.
3. **Retention on the core action:** users who did `CORE_ACTION_completed`, returning week over week.

Group them on one board (for example "Weekly numbers").

Rough ranges people quote for subscription apps (use them only as a sense check, they vary widely by category and
price): paywall view to trial start often lands around 5 to 15 percent, and trial to paid around 30 to 60 percent.

## Step 7: the weekly loop

Small numbers swing. With a few hundred users, one change looks like a win or a loss by chance. Agree a rhythm:

1. **Look** at the board once a week, same day.
2. **Find** the biggest drop in the funnel.
3. **Guess** one reason, written down.
4. **Change** one thing aimed at that step.
5. **Wait** for enough new users to see a difference.
6. **Compare** the same step before and after.

Keep a short decision log in the repo: date, what changed, why, what happened.

## Keep it current

When a flow changes (a new onboarding question, a new paywall placement), update the event plan in the same change
and re-verify the affected events. An event plan that no longer matches the app is worse than none.

## Done when

- The plan is in the repo and every event in it is wired and verified.
- `identify` uses an opaque ID; no personal data in events; the privacy label matches.
- The three funnels exist, exclude debug traffic, and the user knows when they will review them.
