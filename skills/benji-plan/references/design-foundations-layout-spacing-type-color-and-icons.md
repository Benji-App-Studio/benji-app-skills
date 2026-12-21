# Make it look and feel premium: Foundations: layout, spacing, type, color and icons

## Foundations: layout, spacing, type, color and icons

You don't need design school, just a short set of rules applied everywhere. Most of what people read as polish is consistency.

### Start native

Native means built from the platform's own parts: on iOS, the system font, standard navigation and tab bars, sheets, toggles and lists. People trust what they recognize; that's how @WasimShips explains his Apple-style paywall's win. Use native components by default and customize what carries your brand: color, illustration, a mascot, one or two signature animations. Native can still look special. A sports-app team that includes [@aswincode](https://x.com/aswincode/status/2051311805926965597) prototyped a live, changing icon for its news tab inside the standard iOS 26 navigation bar. If your AI builder hands you something that feels like a web page, tell it to make the interaction behave like native iOS.

Native isn't the same as stock, though, and here builders disagree. Alex Slater says the mistake he sees most in vibe-coded apps is defaults everywhere: plain SF Symbols on the tab bar, the default font, small text. To him that looks obviously iOS and not worth paying for, and his fix is custom fonts. That cuts against the SF Pro and SF Symbols advice below, and @WasimShips' result came from a whole paywall, not from fonts or icons, so it doesn't settle the question. A middle path: keep native structure and behavior, which carry the trust, and make the visible brand layer your own, with a display font for headlines, a consistent icon set and your color.

### Layout

- **One idea and one obvious main action per screen.** Secondary actions look quieter: a muted color or a plain text button.
- **Make the most important thing biggest.** That's all hierarchy is: one thing leads, the rest steps down in size, weight or color.
- **Keep groups to 3 or 4 items.** Working memory holds about 4.
- **For younger audiences, go further:** very large type, very little text, progress always visible, early personalization, unmistakable feedback when something is done.
- **Main button near the bottom,** where the thumb rests. Show the product before you explain it.

### Spacing, shape and depth

- **One spacing scale, no exceptions.** A common convention is multiples of 4 or 8 (4, 8, 12, 16, 24, 32, 48). Random gaps are why a screen feels off when nobody can say why.
- **1 or 2 corner radii** for the whole app.
- **Depth from light, not borders.** Swap the single dark shadow for faint layers: a hairline ring where the card meets the background, a small, close shadow right under the edge and a broad, very soft one, each at roughly 2–8% opacity. [@kvnkld](https://x.com/kvnkld/status/2066863634949779464), a designer known for polished components, uses this everyday card in CSS (web styling code): `0 0 0 0.5px rgba(0,0,0,0.08), 0 1px 2px rgba(0,0,0,0.05), 0 2px 4px rgba(0,0,0,0.02)`.
- **Turn it all into design tokens.** A token is a named value, like `radius-card` or `ease-smooth`, that every screen uses instead of a one-off number. Define them for colors, type, spacing, radii, shadows, durations and curves before your first component. @kvnkld estimates that telling the model to use only your tokens removes 80% of the generic AI look.

### Type

- **1 family, 2 at most.** On iOS, SF Pro, the system font: legible at every size and already native. If you take Alex Slater's custom-font advice, add one display font for headlines and big numbers, and keep SF Pro for body text and small labels, where legibility matters most.
- **2 weights do most of the work** (regular and medium), plus a heavier one for big headlines.
- **A short size scale.** A product-design cheatsheet from [@_heyrico](https://x.com/_heyrico/status/2063998746757886299), made for a dense, dark interface, uses 12, 13 (base), 14, 16, 18 and 24 px. Consumer onboarding runs much bigger. Support Dynamic Type, the iOS setting for larger text, and check that nothing breaks at the biggest size.

### Color

- **Start with 3:** text, background and one accent for the main action, plus shades of your neutrals. [@marclou](https://x.com/marclou/status/2065385672991752210), who has built 35 startups in public, recommends black text on a white background, with a single color saved for the buy button.
- **Make the main action break the pattern.** People notice whatever breaks from its surroundings (the Von Restorff effect). A main button that blends in gets missed.
- **Dark can feel calm and expensive.** Opal ($800K a month, according to @matteo_spada) pairs dark mode with glowing gems and smooth animation for a focused, tranquil mood. On paywalls, a dark background with gold accents tells people this is the pro tier: @WasimShips reports charging $19.99 a month where competitors charged $9.99, and credits the look. One data point, not a law.
- **Check contrast.** Body text needs a contrast ratio of at least 4.5:1 against its background (the common WCAG accessibility guideline), in light and dark mode. And skip purple gradients, the most recognizable AI default.

### Icons

- **1 family, 1 stroke weight, 1 style.** Mixed strokes are an instant tell. The cheatsheet above uses Nucleo icons at a 1 px stroke; on iOS, Apple's SF Symbols match SF Pro in matching weights. Used untouched on every screen, though, they invite Alex Slater's complaint above. Where icons carry the brand, as on a tab bar, that's the place for a custom set drawn in one style.
- **Show selection with shape,** such as a filled or heavier icon, not color alone. Color-blind users benefit too.
- **Treat your app icon as your first design.** Bright, simple, one idea that reads at tiny sizes. @seraleev ties a bright icon (plus strong screenshots) to higher install conversion. Browse Icon Museum for references, build layered icons in Apple's Icon Composer, and never resemble another brand.

### Words and states

- **Write like a person.** `Nothing logged yet. Add your first meal.` beats `No entries found`.
- **Numbers over adjectives.** `Fast` means nothing; `Logs a meal in 3 seconds` paints a picture. Only use true numbers.
- **Buttons name the action:** `Scan my meal`, not `Submit`. Paywall button wording is a test for [the paywalls guide](../../benji-money/references/paywalls-overview.md).
- **Design every state.** A button is idle, pressed, loading, disabled or done; a list is empty, loading, full, failed or offline. AI builders make the happy path unless you ask. Empty states get a visual, one sentence and one action. Loading gets skeleton screens (grey placeholder shapes) instead of spinners, plus optimistic updates (show the result at once, save in the background). Errors say what happened and what to do. Success gets a visible confirmation and a haptic. Some states only reveal themselves once you use the build, and that's where much of the polish lives.
