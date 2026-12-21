# Launch on the App Store and get found: Screenshots and the preview video; Make an icon that stands out in search

## Screenshots and the preview video

### Win the search results first

[@designerants](https://x.com/designerants/status/2086017612153000375), a designer who makes store creatives, notes that many people never open your product page. They install from the results, which show your icon, name, subtitle, rating, and first screenshots or preview video. @kedytcom claims 90% of users make up their minds from the first 2 screenshots without scrolling. Treat that as an estimate, but design as if it's true.

@designerants argues that Apple's newer search-results slot matters even more than the page header, because it reaches people before they choose. Write it like an ad that answers the search. The next section covers both slots.

### Use Apple's new creative slots

On top of screenshots and preview videos, Apple now lets you upload creative assets: artwork or short videos that sit in 3 places. From iOS 27 they show across the App Store, including when Apple features you.

- **Product page header.** The first thing people see when they land on your page. Use it for one clear idea aimed at someone who has never heard of you, such as your core promise, a new feature or a seasonal moment. Busy artwork wastes it.
- **Search results.** Your creative appears in the results before anyone taps through. People searching want something specific, so make your app's purpose obvious at a glance and show the real interface. If you don't add one, Apple falls back to your in-app events, preview videos or screenshots.
- **In-app events.** Time-limited moments inside your app (a challenge, a new season, a live session, a big update) get their own cards in search and on your page. Each event needs a landscape card and a portrait details image. Design them to sit alongside the event-type badge Apple adds, not repeat it.

Apple published a free guide for all of this: search **App Store Asset Best Practices and Resources** on developer.apple.com. It includes ready-made header and search templates for Photoshop and Pixelmator (Figma and Sketch get only the universal template), with the safe areas marked so nothing important gets cropped on smaller screens. You can make one universal asset that works in both the header and search slots, so people see the same visual everywhere.

**How to make the video versions work**

- **Pick the poster frame on purpose.** It's what people see before the video plays, so it has to work as a still image.
- **Lead with your best moment.** Open on the value or the magic moment, then slow down. Rapid cuts are hard to follow, and Apple calls them out.
- **Assume no sound.** Videos are muted by default: on your page people can turn sound on, but in search results they can't. Every point has to land silently. Treat music as background feel, not information.
- **Make the loop seamless.** These videos autoplay and repeat, so the last frame should flow into the first without a jump.

**What gets these assets rejected**

Apple's rules for creative assets are stricter than for screenshots:

- no specific prices or discounts, website addresses or copyright symbols;
- no awards or claims you can't prove;
- no logos or mentions of other platforms or stores;
- no Apple badges like Editor's Choice or App of the Day, even if you've earned them, because Apple already shows those itself;
- everything must suit a 4+ audience, even if your app is rated older;
- the artwork has to relate to what your app actually does.

**Where to set it up**

Upload them in App Store Connect, either with a new app version or in the Asset Library, which holds every approved image, video, preview and screenshot in one place and shows where each can appear. The product page preview tool shows how the header, name, screenshots and search asset will look before you publish. To find which version wins, test alternative headers with product page optimization, and use custom product pages to match different ads ([the ads guide](../../benji-grow/references/ads-overview.md)).
*Growth & Marketing › Asset Library: click + › Upload Creative Assets for header and search-results artwork. Screenshot: Apple's App Store Connect Help*

| Slot | Shape | Size | Video length | Files |
|---|---|---|---|---|
| Product page header | 21:9 | 3840 x 1646 | 5–30 seconds | PNG; video in .mov, .m4v or .mp4 |
| Search results | 3:2 | 1920 x 1280 up to 3840 x 2560 | 5–30 seconds | JPEG or PNG; same video formats |
| One universal asset for both | 16:9 | 5244 x 2950 | Image only | PNG |
| In-app event card | 16:9 | 1920 x 1080 up to 3840 x 2160 | 5–30 seconds | JPEG or PNG; same video formats |
| In-app event details | 9:16 | 1080 x 1920 up to 2160 x 3840 | 5–30 seconds | JPEG or PNG; same video formats |

Videos run at 30 or 60 frames per second. Images can't have transparent areas. Apple updates these specs, so check its creative assets specifications page before you export.

### What converts

[@scrnshtstudio](https://x.com/scrnshtstudio/status/2084639025587990703), a screenshot studio, puts the first screenshot's job simply: state the value proposition. Around that:

- **Verb-first headlines, big type, strong contrast.** @seraleev shared this formula for screenshots he says helped [@adamlyttleapps](https://x.com/adamlyttleapps/status/2037883637035847814) reach $70K a month.
- **A bold claim instead of a feature,** with the real product doing the selling and varied mockup sizes to keep the eye travelling. [@screenshotfirst](https://x.com/screenshotfirst/status/2027385558142788049), the studio behind that advice, says this mix can raise conversion 3–10%.
- **1 transformation frame:** input on the left, result on the right. @screenshotfirst called it the single change to make if you only make one.
- **Let visual output fill the frame.** When the result is the hero (art, photos, a score), drop the phone mockup, or end on a grid of varied results.
- **Match your marketing.** If a creator pitches faster meal logging, screenshot 1 should promise exactly that.

### Copy formulas

| Formula | Pattern | Example (imaginary apps) |
|---|---|---|
| Verb + outcome | [Verb] [result] [how fast or easy] | Plan your whole week in 2 minutes |
| Bold claim | The [simplest] way to [job] | The simplest way to quit doomscrolling |
| Before and after | [Their input] in, [result] out | Your run in, a poster out |
| Pain removed | No [annoying step]. Just [result]. | No calorie maths. Just snap your plate. |
| Made for you | A [plan/score] built for your [goal] | A workout plan built around your week |
| Proof | [Real rating or number] from [who] | 4.8 stars from 2,000 runners (only if true) |
| Feature as benefit | [Feature], so you [benefit] | Smart reminders, so your streak survives busy days |

Keep each headline to 2–7 words, readable at thumbnail size, and provable.

### Make a first set in minutes

Your first set doesn't need a designer. Slater builds a 3-frame set on screen in Figma and says the layout takes under 2 minutes once the raw screenshots are ready:

1. **Check the sizes first.** In App Store Connect, open the media manager (the screenshots area of your version page) and note the pixel sizes it accepts for each iPhone display. Slater laid his frames out at a size he remembered, 1242 x 2688, and the first slot he tried rejected them. The slots for other display sizes sat further down the page, a layout he calls confusing since Apple's redesign.
2. **Capture the screens.** Screenshot your app's key screens on a phone and move them to your computer (he uses AirDrop). Use a regular iPhone: his came from an iPhone Duo and looked oddly cropped in the tall frame.
3. **Lay out 1 frame.** A plain, light background that contrasts with your text, the screenshot placed large with rounded corners (he uses a radius of 50), and a short headline in very large type. He tried 250 and 200 before settling on 170 px on the 1242-px-wide frame.
4. **Duplicate it for each step.** Swap in the next screenshot and headline. His aim is to "push someone through the entire process", so the 3 frames follow a user through the app in order: *scan your menu*, *find best option*, *see your macros*.
5. **Export them together.** Group each frame, select all 3, export them in 1 go and drop them into the media manager.

That set already follows the rules above: 1 idea per frame, verb-first headlines, the real app at work. Treat it as version 1. The storyboard template below has room for 8 frames when you're ready to do more.

### The preview video

An app preview (up to 30 seconds; you can add up to 3) autoplays without sound in search results and on your page. It sits in front of your screenshots, and in the results it takes your first screenshot's place, so a weak one costs you your best image. Apple requires footage captured from the app itself; text overlays and narration are fine. If you don't have a preview yet, add one. Give it a beginning, middle and end, such as the problem, the app solving it and the result.

- Open on the magic moment. @jakecastilloooo says Cal AI's team built its onboarding to show it within 10 seconds, and a preview has less time.
- Teach, don't just show. [@bidah](https://x.com/bidah/status/2053071057737679138), who builds onboarding videos, points out that a raw screen recording only proves a feature exists; slowing down on the key screen and highlighting each tap shows what it does.
- Caption every beat, because most people watch muted.

### Localize the pictures, not just the words

Localizing a sports app, @screenshotfirst matched the sport, map, player names, kit colours, flags and crests to each market. The post it was answering came from another app maker, @hiddevdploeg, who swapped the artists featured in his screenshots for each country. Small cultural cues tell visitors the app was made for them.

**Screenshot storyboard template**

```text
SLOT 1  THE PROMISE (likely visible in search results)
        Headline: [Verb] [outcome] [speed or ease], 2-7 words
        Visual: the magic moment, real UI, big
        Test: can a stranger say what the app does from this frame alone?
SLOT 2  THE TRANSFORMATION: [Their input] in, [result] out (before | after)
SLOT 3  THE DIFFERENCE: No [pain]. Just [result].  OR  The [simplest] way to [job]
SLOT 4  MADE FOR YOU: A [plan / score / feed] built for your [goal]
SLOT 5  CORE FEATURE: [Feature], so you [benefit]
SLOT 6  PROOF: [real rating / user count / Apple feature / press], true and current
SLOT 7  THE RANGE: a grid of varied results
SLOT 8  PROGRESS (optional): [streak / results over time]

EVERY SLOT
- 1 idea, readable at thumbnail size, high contrast
- Same promise and wording as your best ad or creator video
- Text AND visuals localized for each market
```

## Make an icon that stands out in search

@seraleev pairs a bright icon with strong screenshots at the top of his formula for higher install conversion. The icon appears everywhere: search results, charts, the home screen and every share.

- **Design the tiny version first.** Shrink it to search-result size beside your top competitors' icons. Does your eye land on yours?
- **1 idea, no words.** A single bold symbol or shape; text can't be read at that size.
- **Bright and high contrast,** on light and dark backgrounds and against competitors' colours.
- **Hint at the category,** so people can roughly guess what the app does.
- **Don't borrow a famous look.** A lookalike of a well-known brand confuses people and invites a copycat rejection.
- **Check every appearance.** Recent iOS versions show icons in dark, tinted and clear styles (clear arrived with iOS 26); Apple's Icon Composer helps you build one that holds up in each.
- **Test it** with Product Page Optimization (last section). Alternate icons must ship inside your app build.

For calibration, browse the top of your category or a curated gallery such as Icon Museum.
