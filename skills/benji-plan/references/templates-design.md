# Templates: Make it look and feel premium

## Make it look and feel premium

#### "Steal like a designer" study template (Template)

```
APP: ________  Why this one (what it does best): ________
Live and earning? (rank, reviews, reported revenue): ________
Who it looks made for: ________   Who it would put off: ________

FIRST 10 SECONDS
- Seconds to understand it: ___   Seconds to first win: ___
- What the first screen shows: ________

DECISIONS
- Onboarding screens: ___   Real product appears on screen #: ___
- Questions asked, and how each answer is used: ________
- Permissions asked, and the screen shown before each: ________
- Always visible: ________   Tucked away: ________
- Reason to come back tomorrow: ________

VISUAL SYSTEM
- Number of colors ___   Where the accent appears: ________
- Type: family ___  sizes ___  weights ___
- Corner radius ___   Spacing: tight / medium / airy
- Icons: family ___  outline or filled ___  selected state ___

FEEL
- Press response, transitions: ________
- Progress and celebration moments: ________
- Haptics: ________   Mascot and its role per screen: ________
- Signature moment (the screen I'd screenshot): ________

STEAL / LEAVE
- 3 patterns I'll borrow: ________
- What I won't copy (brand, icon, art, copy): ________
- Why it works, in one sentence: ________
```

#### DESIGN.md starter (Template)

```
DESIGN.md FOR [APP NAME]
Personality: [3 words]. Feels like: [reference app or object].
Made for: [audience]. Must never feel: [what would make them cringe, e.g. clinical].
Native iOS first. Use system components unless this file says otherwise.

COLOR (only these tokens)
bg #____  surface #____  text #____  text-muted #____
accent #____ (main action only, one per screen)  success #____  danger #____
Dark mode: ________. Body text contrast at least 4.5:1.

TYPE
SF Pro. Weights: regular, medium, bold (headlines only).
Display font (optional, headlines and big numbers only): ________.
Sizes: caption __ / body __ / title __ / headline __. No other sizes.

SPACE AND SHAPE
Spacing: 4, 8, 12, 16, 24, 32, 48 only. Radius: card __ button __ sheet __.
Shadows: faint layers (hairline ring + close + soft), 2-8% opacity.

ICONS
One family: ________. Selected = filled. Never mix sets.

MOTION
ease-smooth cubic-bezier(0.22, 1, 0.36, 1) | ease-pop cubic-bezier(0.35, 1.55, 0.65, 1)
Entrance: fade + 6 px rise + 2 px blur clearing, 280-320 ms.
Press: scale 0.98. Drags and live numbers: springs. Tiny overshoot only.
Reduce Motion: instant changes, no decorative loops.

HAPTICS
Light on taps, toggles, snaps. Success on completions. Never on scroll.

STATES
Every component: idle, pressed, loading, disabled, success, error.
Empty = visual + one sentence + one action. Loading = skeletons.

NEVER
Purple gradients, glows, gradient buttons, one-off values,
2 accents on one screen, fake reviews, badges or timers.
```

#### Prompt: redesign one screen with AI (Prompt)

```
You are a senior iOS product designer and engineer. Redesign ONE screen.

CONTEXT
App: [who it helps, what outcome]. Screen: [name].
Its single job: [what the user must understand or do]. Next step: [screen].

INPUTS (attached)
1. Screenshot of the current screen
2. 2-3 reference screenshots, with what I like in each: [notes]
3. DESIGN.md. Use ONLY its tokens. No one-off colors, sizes, radii, shadows or timings.

STEP 1 - CRITIQUE (no code yet)
List the 5 biggest problems, worst first. Check hierarchy, number of actions,
spacing, type sizes, accent use, icon consistency, contrast, missing states,
and generic copy.

STEP 2 - DIRECTIONS
Describe 2 directions in words (layout, what is biggest, where the main action
sits, what moves). Recommend one and wait for my choice.

STEP 3 - BUILD
Native iOS components. One primary action near the bottom. Max 4 items per group.
States: [empty / loading skeleton / error / success / pressed / disabled].
Motion: entrance = fade + 6 px rise + 2 px blur, 280-320 ms on ease-smooth;
press = scale 0.98; tiny overshoot only; honor Reduce Motion.
Haptics: light on taps, success on completion.

STEP 4 - CHECK
Screenshot light mode, dark mode and the largest text size. Compare with the
references and DESIGN.md and fix what's off. Show before/after screenshots and
list every value you changed. Touch nothing outside this screen.
```

#### Design review checklist (Checklist)

```
FIRST 10 SECONDS
[ ] A stranger can say what the app does after 5 seconds on the first screen
[ ] The core action, or a demo of it, shows up within the first few screens
[ ] Every rating, award or press mention shown is real

LAYOUT
[ ] One job and one obvious main action per screen, near the bottom
[ ] One element clearly leads; secondary actions look quieter
[ ] No group has more than 4 items; text is short, key numbers are big

CONSISTENCY
[ ] Every color, size, radius, shadow and timing is a DESIGN.md token
[ ] 1 font family (plus at most one display font), a short size scale, 2-3 weights
[ ] 1 accent color, used for the main action
[ ] 1 icon family; selected states change shape, not just color
[ ] Headlines, icons and color carry your brand, not untouched defaults
[ ] Shadows are faint and layered

STATES
[ ] Empty states: visual + one sentence + one action
[ ] Skeletons instead of spinners; nothing looks frozen
[ ] Errors say what happened and what to do next
[ ] Buttons have pressed, loading, disabled and done states

FEEL
[ ] Every tappable element responds to a press
[ ] No default easing or bounce; overshoot is tiny
[ ] Haptics on taps, snaps and successes, never on scroll
[ ] The first win gets a visible celebration
[ ] Reduce Motion is honored

TRUST
[ ] Close and skip are visible from the start
[ ] Price, period and renewal terms are readable next to the button
[ ] No fake reviews, testimonials, badges, timers or scarcity
[ ] Loading and analysis screens reflect real work
[ ] No typos on any screen
[ ] Cancel, restore and manage subscription are easy to find

DEVICES
[ ] Checked on an older, smaller iPhone, in dark mode, at the largest text size
[ ] Body text contrast at least 4.5:1
[ ] Nothing resembles another brand's icon, mascot or colors
```
