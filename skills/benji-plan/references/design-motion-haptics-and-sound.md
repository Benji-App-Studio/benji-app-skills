# Make it look and feel premium: Motion, haptics and sound

## Motion, haptics and sound

Motion is how your app answers the user. Used well, it explains what just happened, links screens, shows progress and rewards effort. Used everywhere, it slows people down and looks like a template.

| Job | Example | Rule |
|---|---|---|
| Feedback | A button shrinks slightly under your thumb | Instant and tiny |
| Continuity | A card grows into its detail screen | Short; never blocks taps for long |
| Progress | A number counts up, a ring fills | Driven by real data |
| Reward | A burst when the first goal is hit | Rare and earned |

### House rules, with numbers

- **Retire the default ease.** An easing curve sets how a movement picks up speed and how gently it lands, and the built-in defaults look generic. @kvnkld's set uses `cubic-bezier(0.22, 1, 0.36, 1)` as the default and `cubic-bezier(0.35, 1.55, 0.65, 1)` with a slight overshoot (a touch past the target, then back) for small pop-ins. He tuned both by feel.
- **Entrances come into focus.** Fade in with a rise of about 6 px and a 2 px blur that clears, over roughly 280–320 ms. Plain fades are everywhere, which is why they look cheap.
- **Everything tappable responds.** Scale to 0.98 while pressed; 0.9 looks like the button caved in.
- **Springs for anything that follows a finger or changes value.** A spring animation moves like a physical object instead of running on a timer. A flicked slider should glide and slow to a stop, give a little at the edge and bounce back. Snap points (values a control is drawn toward) should catch the handle when it's close and need a deliberate pull to release.
- **Change numbers and icons gracefully.** Roll digits, cross-fade play into pause, and while a task runs, let the label shimmer on a loop of about 2 seconds instead of showing a spinner.
- **Keep overshoot tiny.** The open motion prompt [@twoclipping](https://x.com/twoclipping/status/2103273003555402193) shared for polished UI reels bans glows, springy bounces, confetti-style particle effects, gradient-filled bars and buttons, icons with uneven strokes, and pauses where nothing moves. A one-off celebration is the exception, because the user earned it.
- **Respect people and phones.** Honor Reduce Motion, the iOS accessibility setting: switch to instant changes and stop decorative loops. On long lists, animate only light properties like position and opacity. Stagger content in, and use a short transition to hide a wait.

On React Native and Expo, [@rossark0](https://x.com/rossark0/status/2057516201975197984) says he built the animated screens before his paywall with Reanimated and SVG, written with Claude Code. SwiftUI has springs built in.

### Haptics

Haptics are the small vibrations a phone gives on a press or a success. They make an app feel physical and take minutes to add. Use a light tick for taps, toggles and snap points, and save firmer feedback for confirmations, finished tasks and milestones. Never buzz continuously, such as on every scroll step. Stick to the system's built-in haptic styles.

### Sound

The sources say little about in-app sound, so be conservative: off or very subtle, tied to rare successes, never needed to understand anything, since many phones live on silent. Sound matters far more in demo and promo videos, where polished pieces time every interface sound to the music's beat. Use tracks licensed for commercial use and read the license.

### Demos that teach

If onboarding includes a video of the app working ([the paywalls guide](../../benji-money/references/paywalls-overview.md) covers where), make it teach rather than show. A raw recording only proves a feature exists. A teaching demo exaggerates the pointer, pauses on key screens and highlights each tap target just before the tap. @bidah's open Claude skill, create-onboarding-video, builds one from your screenshots. Builders also mention Screen Studio and Rotato for recordings and mockups, and Remotion, Hyperframes, GSAP and Three.js for motion made in code. Copy the best motion prompts' habit: storyboard, check a few stills, then render.
