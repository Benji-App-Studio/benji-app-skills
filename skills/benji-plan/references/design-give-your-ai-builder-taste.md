# Make it look and feel premium: Give your AI builder taste

## Give your AI builder taste

Coding agents produce bland or garish UI because they've seen little good design and you gave them nothing specific. Fix the inputs. Builders praise recent models for UI, such as Claude Opus 5.5, GPT-6 Astra, or Fable 5.1 with the appllama MCP (Fable 5.2, an optional update, came out on 9 Nov 2026). Even a fan of that last pairing, [@jaimintf](https://x.com/jaimintf/status/2095167781591531698), notes the model does its best work only with good context, and [@froessell](https://x.com/froessell/status/2036409533560480236), a product designer at a big online retailer, says context, not cleverer prompts or tools, made the difference for him.

### Step 1: Write a DESIGN.md

A DESIGN.md is a markdown file in your project that lists your visual rules: colors, type, spacing, radii, shadows, motion, states and things to never do. The agent reads it before UI work and stops guessing.

@froessell learned this the hard way. Asking an AI tool to rebuild an approved Figma design in SwiftUI cost him 15 minutes just to connect and 45 more before he gave up on the wrong spacing and colors. Then he had Claude Code read his team's components, tokens and styles through the Figma Console MCP, browse the live site on desktop and mobile, and write one design.md cheat sheet. After that, tools like Variant AI and Google Stitch produced work close to the real product from the start. (MCP, or Model Context Protocol, is a standard way to plug tools like Figma into an AI assistant.)

Write yours from your study template, generate one from a site you admire with the URL-to-DESIGN.md tool [@MengTo](https://x.com/MengTo/status/2041141824283365521) built and then swap in your own brand, or learn the structure from a free library of 2,000 DESIGN.md files shared by [@bbssppllvv](https://x.com/bbssppllvv/status/2049924037111841027), Awesome DESIGN.md or getdesign.md. A file copied from a famous brand gives you its look, so always fill in your own values.

**DESIGN.md starter**
```text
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

### Steps 2 to 5: references, numbers, feedback, taste

- **Show, then tell.** Attach screenshots of the patterns you want and use the real names of things: a bottom sheet (a panel that slides up from the bottom) that stops at half and full height, not a popup thing. If you can't name an element, [@argofowl](https://x.com/argofowl/status/2076284369883615555), a designer, built a searchable dictionary of UI terms for exactly this. Describe feelings with a physical reference: a card that flips like a playing card turned over on a table, quick, with a soft landing. The fastest version is Alex Slater's: screenshot a screen you'd pay for, give it to Codex and ask for an app that looks like it. That gets you the structure fast; your DESIGN.md then has to make it yours, or you've shipped a lookalike.
- **Numbers, not adjectives.** Give the curve, the ms and the px, never premium or smooth. Paste your tokens first and ban one-off values. List every state you want, since models tend to build only those, and change one thing per round. From Figma, point the agent at the selected frame and spell out every property to copy: padding, gaps, color tokens, corner radius, and each text style's size and weight. No handoff is pixel-perfect on its own.
- **Close the loop.** Some agents, such as Codex Desktop in the workflow [@PrajwalTomar_](https://x.com/PrajwalTomar_/status/2051701724617003061) describes, build the app, take a screenshot, check the layout with vision and iterate; ask yours to compare every changed screen with your references and DESIGN.md. A free, open-source tool that [@om_patel5](https://x.com/om_patel5/status/2036599662665249060) shared lets you draw on the screen (ring the problem area, draw an arrow, jot a note) instead of describing it. An open skill from [@Ibelick](https://x.com/Ibelick/status/2077407794341302719), improve-ui, reads your DESIGN.md, styles and shared components, spots where the interface contradicts its own rules and proposes fixes.
- **Keep the last stretch.** Some builders, such as [@noahxops](https://x.com/noahxops/status/2104963779972993484), claim the newest models have solved design. @kvnkld, whose AI-built components get shared widely, disagrees: the model builds fast, but it didn't decide that a press should shrink to 98% rather than 95%. He puts prompts at roughly 90% of the result and your judgment at the last 10%. Train that judgment by studying great apps and asking why each one feels right.

**Prompt: redesign one screen with AI**
```prompt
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

### Design tools named in the sources

| Job | Tools |
|---|---|
| Generate UI from prompts | Claude Design, Google Stitch, Variant AI, Paper, Figma Make |
| Design files and handoff | Figma (variables, auto-layout, variants), Figma MCP, Figma Console MCP, Anima Agent (turns a Claude Design page into editable Figma layers) |
| Rules for agents | DESIGN.md, Awesome DESIGN.md, getdesign.md |
| Build and check | Claude Code, Codex, Codex Desktop, improve-ui |
| Components and animation | Intent UI (492 polished blocks), Reanimated with SVG |
| Demo and promo motion | Remotion, Hyperframes, GSAP, Three.js, Screen Studio, Rotato, create-onboarding-video |
| Images, mascots, brand assets | ChatGPT, Midjourney, Higgsfield with Kling 3.0, Moda |
| Icons | Icon Museum, Icon Composer, Nucleo |
