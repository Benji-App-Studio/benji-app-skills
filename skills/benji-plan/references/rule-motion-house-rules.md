# Rule: motion house rules, with numbers

From the guide ["Make it look and feel premium"](design-overview.md), section "Motion, haptics and sound", subsection "House rules, with numbers".

## Why there's a rule

> "Motion is how your app answers the user. Used well, it explains what just happened, links screens, shows progress and rewards effort. Used everywhere, it slows people down and looks like a template."

| Job | Rule |
|---|---|
| Feedback (a button shrinks under your thumb) | Instant and tiny |
| Continuity (a card grows into its detail screen) | Short; never blocks taps for long |
| Progress (a number counts up, a ring fills) | Driven by real data |
| Reward (a burst when the first goal is hit) | Rare and earned |

## The house rules

- **Retire the default ease.** @kvnkld's set uses `cubic-bezier(0.22, 1, 0.36, 1)` as the default and `cubic-bezier(0.35, 1.55, 0.65, 1)`, with a slight overshoot, for small pop-ins. He tuned both by feel.
- **Entrances come into focus.** Fade in with a rise of about 6 px and a 2 px blur that clears, over roughly 280–320 ms. Plain fades are everywhere, which is why they look cheap.
- **Everything tappable responds.** Scale to 0.98 while pressed; 0.9 looks like the button caved in.
- **Springs for anything that follows a finger or changes value.** A flicked slider should glide and slow to a stop; snap points should catch the handle when it's close and need a deliberate pull to release.
- **Change numbers and icons gracefully.** Roll digits, cross-fade play into pause, and while a task runs let the label shimmer on a loop of about 2 seconds instead of showing a spinner.
- **Keep overshoot tiny.** No glows, springy bounces, confetti-style particles, gradient-filled bars or buttons, uneven icon strokes, or pauses where nothing moves. A one-off celebration the user earned is the exception.
- **Respect people and phones.** Honor Reduce Motion (instant changes, no decorative loops). On long lists animate only light properties like position and opacity.

## The matching review checks

From the guide's design review checklist, under "Feel": every tappable element responds to a press; no default easing or bounce, overshoot is tiny; haptics on taps, snaps and successes, never on scroll; the first win gets a visible celebration; Reduce Motion is honored.

## When to apply it

- When you write the motion section of your DESIGN.md, so your AI builder uses these values everywhere.
- In the design review before you ship.
