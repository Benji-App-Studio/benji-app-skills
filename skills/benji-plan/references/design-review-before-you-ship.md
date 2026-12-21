# Make it look and feel premium: Review before you ship

## Review before you ship

@seraleev says using your own app is how you find better UX. Do it more than feels necessary.

- **Use it like a stranger.** Fresh install, new account. Tap things in the wrong order, deny every permission, leave fields blank, type nonsense, quit mid-onboarding and reopen, come back the next day. Then hand it to friends without a word and watch silently where they hesitate. Each snag you fix makes the app feel safer.
- **Test the phones your users have:** an older, smaller iPhone (heavy screens fail there first, as 2025 Wrapped found), dark mode, the largest Dynamic Type size, Reduce Motion on and a slow network.
- **Filter feedback.** The designer [@desgnwitkinsley](https://x.com/desgnwitkinsley/status/2082582265465635068) describes the trap: one person wants fully rounded buttons, another 10 px corners, a third square ones, and you end up changing things without improving anything. Ask which user problem each suggestion solves. Problems get explored; pure preferences get a thank-you.
- **Measure.** Track drop-off and screenshot rate per screen. Test visual changes with an A/B test (2 versions shown to different users), expect many to do nothing, as Emma found, and keep the ones that move a number. Put your next hour into the screen most people see.

**Design review checklist**
```checklist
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
