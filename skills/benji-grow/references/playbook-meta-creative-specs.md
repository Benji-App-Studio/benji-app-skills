# Meta ad creative specs by placement

Use this with the document [playbook-meta-ads](playbook-meta-ads.md) when you brief, generate or check a creative.

Collected from Meta's Ads Guide, Business Help Center and developer docs on 2 October 2026, read in a normal browser session without logging in. Every number has its source URL in section (e). Meta changes these: when a decision depends on an exact number, re-check the cited page.

Quick defaults for generating creatives:
- **9:16, 1440x2560** (at least 1080x1920): Stories, Reels, Instagram Feed/Explore video, Audience Network. Keep the top 14%, bottom 35% and 6% each side clear of text, logos and faces (bottom 40% if the ad carries disclaimers).
- **4:5, 1440x1800**: Facebook/Instagram Feed images (Facebook Feed video too).
- **1:1, 1440x1440** (at least 1080x1080): carousel cards, Marketplace, search, right column.
- **16:9 or 1.91:1**: in-stream video, search, right column; least screen on phones.
- Video: hook in the first 3 s, about 15 s or less, captions for sound-off, music plus voice-over for sound-on.
- App promotion: single image, video, carousel and flexible format work; collection does not.

---

## (a) Formats

| Format | What it is (Meta's words, condensed) | Key constraints | Source |
|---|---|---|---|
| Single image | JPG/PNG. "For best results, we recommend using a JPG or PNG file" (BMP, HEIC, WEBP, TIFF, etc. are also accepted) | Max 30 MB. Ratio and resolution vary by placement, see (b) | Ads Guide image pages; help 523719398041952 |
| Single video | MP4, MOV or GIF recommended (30+ containers accepted). H.264, square pixels, fixed frame rate, progressive scan, stereo AAC at 128 kbps+. "Should not contain edit lists or special boxes in file containers" | Max 4 GB. Length varies by placement, see (b) | Ads Guide video pages; help 1640701476174343 |
| Carousel | 2 to 10 image/video cards, each with its own headline, description, link and CTA | Help article: 1:1, 4:5 or 9:16 on Facebook (4:5 **only** for Advantage+ catalogue carousels). Recommended video length "15 seconds". Instagram feed: 4:5 for image-only carousels, 1:1 only when the carousel contains video | help 1114358518575630; Ads Guide carousel pages |
| Collection | Cover image or video plus 3 product images. Opens an Instant Experience, which is **required** | 1.91:1 to 1:1 in feeds. IG Reels: cover 9:16 and products 1:1, min 500x888. FB Reels: Advantage+ catalogue source only. **Not available for the App promotion objective** | Ads Guide collection pages; help 279271845888065 |
| Instant Experience (formerly Canvas) | Full-screen mobile landing page that can be attached to most formats | Image fit-to-width: 1080 px wide recommended. Tilt-to-pan: 1920 px tall recommended. Video: MP4/MOV, autoplays muted and loops, fit-to-width 720 px recommended. "Keep your videos under two minutes" and "use captions" | help 1493359177637102, 303060313519917 |
| Flexible ad format | Upload up to 10 images and videos. The delivery system decides whether to show single image, video or carousel per person and placement | Traffic, engagement, sales and **app promotion** objectives only. The page says it "may not be available to you" and points to multi-media ads. API: `asset_feed_spec.ad_formats = AUTOMATIC_FORMAT` | help 835561738423867; developers asset-feed-spec |
| Flexible media (not the same thing) | Lets a single image or video ad deliver to additional placements, for example a 9:16 asset shown in Feed | Single image or video only. All 6 objectives. On by default. It detects cropped images and blocks them; it cannot do this for video | help 1126725172362626 |
| Advantage+ creative | Per-ad AI enhancements, some on by default. Examples: flex media, image generation and expansion, text generation and improvements, add music, video subtitles, translations, overlays, animation, Enhance CTA | Can alter uploaded media and text. Text generation produces up to 5 variants of primary text and headline | help 297506218282224, 223409425500940 |
| Advantage+ app campaigns | Automated campaign for app installs | "up to 50 unique images or videos", "up to 5 primary text options and up to 5 headlines". Change creative "2-4 times per month". Playables and Instant Experiences are allowed | help 716015512512235, 711378409718185 |
| Playable ads | Interactive try-before-install preview. Delivers to FB/IG Feeds, Stories and Reels plus Audience Network, and works inside Advantage+ app campaigns | HTML5 file or zip of **max 5 MB**, no mraid.js, no network calls, **portrait** and responsive, call `FbPlayableAd.onCTAClick()`. Zip: index.html at root, at most 100 files. A lead-in video is also required (any aspect ratio) | help 2138506633095259, 412951382532338 |
| Stories / Reels ads | These are placements, not separate formats: image, video, carousel or collection inside the Stories or Reels surfaces | See (b) | Ads Guide |
| Dynamic / Advantage+ catalogue ads | Generated from a product catalogue. Note only, not relevant to an app | Unlocks 4:5 carousel, Reels carousel product tiles and Reels collection | help 103816146375741, 682655495435254 |
| Slideshow | Video-like ad built from images | Listed on the formats page | facebook.com/business/ads/ad-formats |
| Partnership ads | Ads run from a creator's handle with their permission (Partnership Ads Hub). No separate creative spec was found | The marketing URL /business/ads/partnership-ads returns 404 | help 526786565561304, 442108830566254 (search results only) |

**Formats available for the App promotion objective, by placement** (help 279271845888065, columns Flexible / Image / Video / Carousel / Collection):
- Flexible, image, video and carousel work on FB Feed, FB profile feed, Marketplace, FB Business Explore, IG Feed, IG profile feed, IG Explore home, FB and IG Stories, FB and IG Reels, FB in-stream reels, Ads on FB Reels, FB and IG search, and Audience Network native/banner/interstitial.
- FB right column has no carousel.
- Messenger Stories has no carousel.
- AN rewarded video has no image, and carousel there is video-only.
- IG Explore home: video 9:16 only, carousel 1:1 only.
- FB and IG Reels carousel: image cards only.
- FB Stories carousel: image only, "with at least three product images".
- **Collection: not available on any placement.**
- **Threads feed and WhatsApp Status are not listed under App promotion.**

---

## (b) Placements: ratio, resolution, length, safe zone (Ads Guide, single image and single video)

"Min" means the minimum width or height. Tolerance means the aspect-ratio tolerance.

| Placement (slug) | Image: ratio and resolution | Video: ratio and resolution | Video length | File limits and minimums | 9:16 safe zone / notes |
|---|---|---|---|---|---|
| **FB Feed** (facebook-feed) | 4:5, 1440x1800 | 4:5, 1440x1800 | 1 s to 241 min | img 30 MB, min 600 w, 750 h at 4:5, tol 3%. vid 4 GB, min 120x120 | Awareness or reach goals hide the headline/CTA footer on mobile |
| FB video feeds (facebook-video-feeds) | 1.91:1 to 4:5. 1:1 at 1440x1440, 4:5 at 1440x1800 | (no video page) | n/a | 30 MB, tol 3% | n/a |
| FB Groups feed / right column video (facebook-groups-feed, facebook-right-hand-column) | Right column image: 1:1, at least 1080x1080, min 254x133. Text on the image is not recommended | 1:1 (desktop or mobile) or 4:5 (mobile only). 1440x1440 or 1440x1800 | 1 s to 241 min | 4 GB | Right column is **desktop-only** |
| FB Marketplace (facebook-marketplace) | 1:1, at least 1080x1080 | 1:1, at least 1080x1080 | 1 s to 241 min | 30 MB / 4 GB | n/a |
| FB search results (facebook-search) | 1.91:1 to 1:1, at least 1080x1080, min 600x600 | 1:1, at least 1080x1080 | 1 s to 241 min | tol 3% | n/a |
| FB Business Explore (facebook-biz-disco-feed) | 1.91:1 to 1:1, at least 1080x1080 | 1:1 or 4:5 (mobile only) | 1 s to 241 min | n/a | n/a |
| FB in-stream video (facebook-instream-video) | 1.91:1 to 1:1, at least 1080x1080 | 16:9 or 1:1, at least 1080x1080 | desktop 5 to 15 s; mobile 5 s to 10 min | 4 GB | Plays in full if 15 s or shorter, otherwise truncated. Skippable after 5 s. Sound "strongly recommended" |
| **FB Stories** (facebook-story) | 9:16, 1440x2560. Shows 8 s | 9:16, 1440x2560 | **1 s to 3 min** | img min 500 w, tol 1%; vid min 250 w | Image page: **14% top, 35% bottom, 6% sides**. Video page: **14% (250 px) top, 20% (340 px) bottom**. Over 15 s is split into cards, then "Play Full" |
| **FB Reels** (facebook-facebook-reels) | 9:16, 1440x2560, min 600x600, tol 3% | 9:16 recommended, 1440x2560 | **"No maximum limit"** | 30 MB / 4 GB | 14% top, 35% bottom, 6% sides. Sound "strongly recommended". "Support for auto captioning: No" |
| Ads on FB Reels, i.e. overlay / post-loop (facebook-facebook-reels-overlay) | 1:1, at least 1080x1080, min 300x300, **tol 0%**. Banner or sticker | 1:1, 1440x1440 | **4 to 15 s** (post-loop) | n/a | Text on the image is not recommended |
| **IG Feed** (instagram-feed) | 4:5, 1440x1800. Min 500 w. Aspect range 400x500 to 191x100 | **9:16, 1080x1920** | 1 s to 60 min | img 30 MB, tol 1%; vid 4 GB, min 250 w | Help: 9:16 video in IG Feed "use the same Safe Zone guidance as Reels and Stories" |
| IG Explore home (instagram-explore-home) | 4:5, 1440x1800 | 9:16, 1080x1920 | 1 s to 60 min | tol 1% | n/a |
| **IG Stories** (instagram-story) | 9:16, 1440x2560. Shows "5 and 16 seconds" | 9:16, 1440x2560 | 1 s to 60 min | img min 500 w; vid min 250 w; tol 1% | **14% top, 35% bottom, 6% sides**. Under 16 s plays in full; 16 s or longer may be split into 1 to 3 cards |
| **IG Reels** (instagram-reels) | 9:16, 1440x2560, min 500 w | 9:16, 1440x2560 | **0 s to 15 min** | vid min 250 w if under 30 s, 500 w if 30 s or longer | **"At least" 14% top, 35% bottom, 6% sides**. Not allowed: licensed music, face or camera effects, GIFs, product tags. Sound "strongly recommended" |
| Messenger Stories (messenger-story) | 9:16, "at least 1080 x 1080". Shows 5 s | 9:16, 1080x1920 | 1 s to 60 s | min 500 w, tol 1% | Image page: 14% (250 px) top, 20% (340 px) bottom. Video page: "14% (250 pixels) of the top and bottom" |
| AN native, banner, interstitial (audience-network-native) | 9:16, at least 398x208 (sic) | 9:16, at least 1080x1080 | 1 s to 2 min | n/a | Video captions: **"Not supported"** |
| AN rewarded video (audience-network-rewarded-video) | (page shows FB Feed copy, see disagreements) | 9:16, at least 1080x1080 | **3 to 61 s** | n/a | Captions not supported |
| **Threads feed** | No Ads Guide page. Help table supports 1.91:1, 16:9, 1:1, 4:5, 2:3 and 9:16 | Same | Not stated | n/a | Mobile only. **No CTA button**. Audio off by default. Reuses existing image, video and carousel ads |
| WhatsApp Status | Not in the Ads Guide. Min 500x320 (help) | 9:16 recommended | 60 min max | n/a | Not available for App promotion |

**Help Center cross-reference tables**

- **Aspect ratios** (help 682655495435254):
  - Feeds: FB Feed recommends 4:5 for image and video. IG Feed recommends 4:5 for images and 9:16 for video. IG Explore: 4:5 images, 9:16 video. Marketplace: 1:1. Right column: 1.91:1.
  - Threads feed accepts all six ratios.
  - All Stories and Reels placements and WhatsApp Status: 9:16 recommended for image and video.
  - FB in-stream reels: 1:1 for images, 4:5 for video.
  - IG search: 4:5 for images, 9:16 for video.
  - On desktop FB Feed, video "will be shown with a 1:1 aspect ratio", which may add black bars.
- **Minimum image pixels** (help 469767027114079):
  - FB Feed: 1080x1080 at 1:1, 1440x1800 at 4:5.
  - Right column and Marketplace: 1200x1200.
  - FB/IG Stories, FB/IG Reels and IG Feed: 1080x1080.
  - AN: 398x208. Messenger Inbox: 1200x1200. WhatsApp Status: 500x320.
- **Video length by placement** (help 817989058548892):
  - FB Feed and Marketplace: 241 min max.
  - In-stream: 5 s to 10 min on mobile, 5 to 15 s on desktop.
  - **FB Stories: 1 to 120 s.**
  - IG Stories, Feed and Explore, and WhatsApp Status: 60 min max.
  - AN native: 1 to 120 s. AN rewarded: 3 to 61 s.
- **IG Stories design requirements** (help 2222978001316177): recommended 1080x1920, **minimum 600x1067**. Video codecs H.264 or VP8; audio AAC or Vorbis. 60 min max. Images show for 5 s.
- **Looping** (help 1160942077279936): Facebook videos of 30 s or less loop for up to 90 s (sometimes 180 s); longer ones don't loop. Instagram loops continuously.
- **Video quality** (help 463540010482232): H.264 and AAC in MOV or MP4, "no larger than 1280 px wide and divisible by 16 px", 30 fps or less, 44,100 Hz stereo. This is legacy guidance and conflicts with the 1440x2560 recommendations above.

**Safe zone master rule** (help 980593475366490):
- 9:16 ads in Stories, Reels, Feed and FB in-stream reels: keep the top, bottom and side edges clear.
- Non-9:16 ratios in IG Feed: keep the bottom and side edges clear.
- On screens taller than 9:16, Meta may "zoom the creative" (cropping outside the safe zone) or letterbox it in black.
- **With disclaimers on Reels ads, keep the bottom 40% clear.**
- Ads Manager has a "Safe Zone guardrail" toggle that shows a yellow overlay.

---

## (c) Text limits (recommended characters; text may be truncated beyond these)

| Placement and format | Primary text | Headline | Description / other |
|---|---|---|---|
| FB Feed, video feeds and Groups (image and video) | 50-150 | 27 | n/a |
| FB Feed carousel (also Groups, video feeds, AN rewarded, Messenger Stories pages) | 80 | 20 | 18. Landing URL required |
| FB Stories (image and video) | 125 | 40 | n/a |
| FB Reels (image and video) | **40** | **55** | n/a |
| Ads on FB Reels (overlay image/carousel; post-loop video) | 60 | 10 (overlay) | n/a |
| FB Reels collection | 72 | 10 | n/a |
| FB Marketplace | 125 (image) | 40 (image); 25 (video and collection) | 30 (image); 20 (carousel) |
| FB search / in-stream | 125 | 40 | 30 (image and video), 20 (carousel) |
| FB Business Explore | 125 | 27 (32 for carousel) | 27 (18 for carousel) |
| Right column | n/a | 40 | n/a |
| IG Feed / Explore | 125 | 40 (image) | up to 30 hashtags |
| IG Stories | 125 | 40 (carousel only) | n/a |
| **IG Reels** | **44** | n/a | n/a |
| Messenger Stories | 125 | 40 | n/a |
| Audience Network | 125 | 40 | 30 (20 for carousel) |
| Generic help guidance (help 223409425500940) | **125** | **40** | **25**. "Primary text should span 1-3 lines at most" |
| Carousel help (help 1114358518575630) | 125 | 40 | link description 25 |
| Advantage+ app campaigns | up to 5 options | up to 5 options | n/a |

---

## (d) Best practices (Meta's own)

**General creative**
- Use vertical or square video: "Most people hold their phones vertically" (help 370852930116232).
- 9:16 for Stories, Status and Reels. 4:5 for single-image Facebook Feed. For in-stream, use 16:9. For AN, use 9:16 (help 103816146375741).
- If you don't provide all four ratio variants (square, vertical, portrait, horizontal), Meta fills the gaps by padding, expanding, cropping or AI. Upload native 9:16 if Stories or Reels matter, and review the auto-crops (help 103816146375741).
- There is no longer a 20%-text limit on images; the text overlay tool is gone. For overlays, use "a modern, clean font in a large enough type size and a contrasting hue" and don't obstruct visuals (help 388369961318508, 980593475366490).
- Starting March 2026, single-media ads on FB Feed no longer show a URL in the footer, and the label changed from "Sponsored" to "Ad" (help 388369961318508).
- If too much text and too few visuals, "your bid cost is increased" (developers app-ads best practices).

**Video**
- Hook early: "Start with your most captivating elements" and put the brand early (business/news "want-to-better-video-ads-for-mobile"; undated legacy post).
- Consider 15 seconds or less: "as short as it can be, and as long as it needs to be".
- "Build for sound off. Delight with sound on." Captions raised view duration "by an average of 12%" (same post).
- Captions: upload an .srt named `name.en_US.srt` or auto-generate them. Auto-captions are English only, FB and IG only (help 1675722002698686).
- FB Reels auto-captioning is not supported per the Ads Guide, so burn captions in.
- Reels: key messages in the safe zone, quality audio and vertical video. 9:16 video with audio had "34.5% lower cost per result compared to image ads" and "2X higher delivery to the Reels placement" (facebook.com/business/ads/facebook-instagram-reels-ads).
- Vertical sound-on Reels video: "4.8% lower cost per action, 5.1% higher click-through rate" (news, 10 Oct 2023).
- Music plus voice-over: "+15-point higher positive response" (same news item).
- Use original audio or the Meta Sound Collection, not licensed music.
- Stories (help 304846896685564):
  - Capture attention "from the first frame" and put key messages at the beginning.
  - Use multiple short scenes, add motion to statics, and mix static with video.
  - Use voiceover or music; mobile-shot footage beats studio footage for recall and intent.
  - Use a central text focal point for conversion.
  - Avoid unnecessary stickers.
  - Leave about 14% top and 20% bottom clear for the IG CTA sticker.

**App promotion and app installs** (most relevant for app builders)
- Advantage+ app campaigns: use the maximum creative volume (up to 50 images or videos, 5 primary texts, 5 headlines). Refresh 2-4 times per month. Don't edit during the learning phase. Playables and Instant Experiences are supported (help 716015512512235, 711378409718185).
- The marketing page says to use "up to 50 creatives along with the best combination of ad formats" (facebook.com/business/ads/meta-advantage-plus/app-campaigns).
- Creative checklist (help 192993617704290):
  - "Describe what your app does."
  - "Emphasise visuals rather than text."
  - "Show images with your app on a device."
  - "Demonstrate value with key numbers."
  - Use a clear CTA; try carousel to show several features.
  - Try playables or Instant Experiences.
  - Run ads when there is new app content.
- Playables: portrait HTML5, 5 MB max, plus a lead-in video (help 412951382532338).
- Register the app and SDK for install optimisation. Otherwise app promotion optimises for link clicks (help 1471413626484885).
- Flexible format works with the App promotion objective, but collection does not.

---

## Where Meta's pages disagree or look stale

1. **FB Stories safe zone.** The image page says 14% top, 35% bottom and 6% sides. The video page says 14% (250 px) top and 20% (340 px) bottom. The Stories best-practice article says 14% top and 20% bottom for the IG CTA sticker. The newest guidance (IG Stories, Reels, help 980593475366490) uses **14/35/6**. Use 14/35/6 as the strict superset.
2. **FB Stories video length.** The Ads Guide says 1 s to 3 min; help 817989058548892 says 1-120 s.
3. **IG Stories carousel.** The help article says max 3 cards; the Ads Guide says 2 to 10 (1 to 3 shown before "Expand story").
4. **Carousel ratio on Facebook.** The Ads Guide says 1:1. The help article allows 1:1, 4:5 (catalogue only) and 9:16.
5. **IG Feed carousel.** The Ads Guide allows 4:5 for image-only and 1:1 for any carousel with video. The objective table says IG Explore and some objectives allow 1:1 only.
6. **Generic text limits** (125/40/25) differ from per-placement Ads Guide values (for example FB Feed 50-150/27, Reels 40-44).
7. **Template copy glitches in the Ads Guide.** `image/audience-network-rewarded-video`, `carousel/messenger-story` and `carousel/audience-network-rewarded-video` show the FB Feed description and FB Feed numbers. The AN native image page says "9:16" with "398 x 208" (which is about 1.91:1). The FB Reels image page says "Due to the small image size... don't add text", which is copied from the overlay page.
8. **Placement lists.** The minimum-pixel help page still lists Messenger Inbox, but the current placement list (help 407108559393196) no longer does. WhatsApp Status, Threads feed, IG profile feed and FB notifications are newer placements with no Ads Guide spec pages.
9. **Video quality.** The video-quality help page ("no larger than 1280 px wide") conflicts with the Ads Guide 1440x2560 recommendation; it is legacy.
10. **Unreachable or missing pages.** "Best practices for mobile video ads" (help 144240239372256) returns "Page Not Found". Help 1530327025203003 (media customisation) returns "content isn't available". facebook.com/business/ads/partnership-ads returns 404. The developers app-ads best-practices page has almost no numbers.

### Suggested presets for briefing your image or video generator
Derived from the above; this is not Meta wording.

| Preset | Size | Covers | Rules |
|---|---|---|---|
| Vertical 9:16 | 1440x2560 (or 1080x1920 minimum) | Reels, Stories, IG Feed video, Explore video, AN, playable lead-in | Keep text and logos inside the box that is 14% from the top, 35% from the bottom and 6% from each side (40% bottom if there is a disclaimer). Video: 5-15 s, hook in the first 1-3 s, burned-in captions, music or VO |
| Portrait 4:5 | 1440x1800 | FB/IG Feed image, FB Feed video | Keep bottom and side edges clear on IG |
| Square 1:1 | 1440x1440 (1080x1080 minimum) | Carousel cards (2-10), Marketplace, search, in-stream, right column | n/a |
| Landscape 16:9 / 1.91:1 | n/a | Optional, for in-stream and right column only | n/a |

Copy fields: primary text of 40-44 characters for Reels and 125 elsewhere (1-3 lines), and a headline of 27-40 characters.

---

## (e) Sources (all official Meta; read 2 Oct 2026)

| URL | What it confirmed |
|---|---|
| https://www.facebook.com/business/ads-guide/update | Ads Guide index (4 formats: image, video, carousel, collection) |
| https://www.facebook.com/business/ads-guide/update/image/{facebook-feed, facebook-instream-video, facebook-video-feeds, facebook-marketplace, facebook-story, facebook-facebook-reels-overlay, facebook-search, facebook-biz-disco-feed, facebook-facebook-reels, instagram-feed, instagram-story, instagram-reels, instagram-explore-home, audience-network-native, audience-network-rewarded-video, messenger-story, facebook-right-hand-column} | Image specs per placement |
| https://www.facebook.com/business/ads-guide/update/video/{facebook-feed, facebook-instream-video, facebook-marketplace, facebook-story, facebook-search, facebook-biz-disco-feed, facebook-facebook-reels, facebook-facebook-reels-overlay, instagram-feed, instagram-story, instagram-explore-home, instagram-reels, audience-network-native, audience-network-rewarded-video, messenger-story, facebook-right-hand-column, facebook-groups-feed} | Video specs, lengths, safe zones and sound per placement |
| https://www.facebook.com/business/ads-guide/update/carousel/{18 placements} | Carousel cards, ratios and text |
| https://www.facebook.com/business/ads-guide/update/collection/{facebook-feed, facebook-video-feeds, facebook-facebook-reels, facebook-marketplace, instagram-feed, instagram-story, instagram-reels, instagram-explore} | Collection specs |
| .../{format}/{placement}/app-installs (18 pages) | App Installs objective specs, identical to the defaults |
| https://www.facebook.com/business/help/980593475366490 | Safe zone rules, 40% bottom for disclaimers, zoom or letterbox behaviour |
| https://www.facebook.com/business/help/103816146375741 | Recommended ratios per placement; auto-adjustment behaviour |
| https://www.facebook.com/business/help/682655495435254 | Ratio support matrix incl. Threads, WhatsApp, search, in-stream reels |
| https://www.facebook.com/business/help/469767027114079 | Minimum image pixels per placement |
| https://www.facebook.com/business/help/817989058548892 | Video length per placement; FB Feed includes the Friends tab from March 2026 |
| https://www.facebook.com/business/help/523719398041952 | Accepted image file types |
| https://www.facebook.com/business/help/1640701476174343 | Accepted video file types |
| https://www.facebook.com/business/help/2222978001316177 | IG Stories requirements (min 600x1067, codecs) |
| https://www.facebook.com/business/help/1114358518575630 | Carousel design specs and copy limits; IG Stories max 3 cards |
| https://www.facebook.com/business/help/223409425500940 | Generic text limits 125/40/25; text generation, up to 5 variants |
| https://www.facebook.com/business/help/388369961318508 | Image best practices; no text limit; no URL footer from March 2026; "Ad" label |
| https://www.facebook.com/business/help/370852930116232 | Engagement tips (vertical, short text, motion, CTA) |
| https://www.facebook.com/business/help/1991663177718491 | Cost-effective creative tips (captions for sound-off) |
| https://www.facebook.com/business/help/304846896685564 | Stories creative best practices |
| https://www.facebook.com/business/help/1675722002698686 | Captions (SRT naming, auto-captions English only) |
| https://www.facebook.com/business/help/1160942077279936 | Looping behaviour |
| https://www.facebook.com/business/help/463540010482232 | Legacy video-quality export settings |
| https://www.facebook.com/business/help/1126725172362626 | Flexible media |
| https://www.facebook.com/business/help/835561738423867 | Flexible ad format (up to 10 media; objectives) |
| https://www.facebook.com/business/help/297506218282224 | Advantage+ creative enhancement list |
| https://www.facebook.com/business/help/279271845888065 | Format x placement availability per objective (App promotion: no collection, no Threads or WhatsApp) |
| https://www.facebook.com/business/help/407108559393196 | Current placement list (Threads, IG profile feed, FB notifications, WhatsApp Status; no Messenger Inbox) |
| https://www.facebook.com/business/help/716015512512235 | Advantage+ app campaigns: 50 media, 5 texts, 5 headlines, refresh 2-4 times per month |
| https://www.facebook.com/business/help/711378409718185 | Advantage+ app campaigns best practices |
| https://www.facebook.com/business/help/192993617704290 | App ad creative checklist |
| https://www.facebook.com/business/help/1471413626484885 | App ads basics (SDK needed for install optimisation) |
| https://www.facebook.com/business/help/2138506633095259 | Playable ads (placements) |
| https://www.facebook.com/business/help/412951382532338 | Playable asset specs (5 MB, portrait, HTML5 or zip) |
| https://www.facebook.com/business/help/1493359177637102 | Instant Experience media layout |
| https://www.facebook.com/business/help/303060313519917 | Instant Experience components supported on IG |
| https://www.facebook.com/business/ads/threads | Threads ads: mobile only, no CTA button, audio off by default, reuses image, video and carousel ads |
| https://www.facebook.com/business/ads/facebook-instagram-reels-ads | Reels stats (34.5% lower CPR, 2X delivery) |
| https://www.facebook.com/business/news/reels-ads-updates-performance-features-automated-creative-suitability-solutions | 10 Oct 2023: Reels vertical sound-on stats; music plus VO +15 pts |
| https://www.facebook.com/business/news/want-to-better-video-ads-for-mobile-well-show-you-how | Hook early, 15 s or less, sound-off design, captions +12% view duration, vertical video (undated legacy) |
| https://www.facebook.com/business/ads/meta-advantage-plus/app-campaigns | Up to 50 creatives |
| https://www.facebook.com/business/ads/ad-formats | Format list incl. slideshow, playables, Instant Experience |
| https://developers.facebook.com/docs/marketing-api/ad-creative/asset-feed-spec | asset_feed_spec formats incl. AUTOMATIC_FORMAT (v25.0 examples) |
| https://developers.facebook.com/docs/app-ads/resources/best-practices | Too much text raises bid cost |

No third-party sources were used.
