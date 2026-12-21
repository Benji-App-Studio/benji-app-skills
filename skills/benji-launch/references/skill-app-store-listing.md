# Write and upload the App Store listing

This is a procedure for the user's coding agent. It assumes the document [skill-asc-setup](skill-asc-setup.md) is done, you know
the App ID (`APP_ID`), and an App Store version exists (see the document skill-asc-release). Commands were checked
against `asc` 6.3.0. Limits come from Apple's App Store Connect Help pages, read December 2026; confirm on
those pages if a number matters.

## Rules for the agent

- Drafting copy and making screenshots happens locally and needs no approval. **Pushing** anything to App Store
  Connect changes the user's account: **STOP**, show the exact text or files, and wait for a yes.
- Use `asc --read-only ...` for every look-around and validation step. Use `--dry-run` first where offered.
- `--replace` on screenshot and preview uploads **deletes** the existing set first. Never use it without saying so
  and getting a yes.
- Never invent claims. Ratings, user counts, awards and "number one" statements must be true and provable today.

## The fields, their limits, and where they live

| Field | Limit (Apple) | Where | Changes need a new version? |
|---|---|---|---|
| App name | 2 to 30 characters | App info | Yes (goes through review) |
| Subtitle | 30 characters | App info | Yes |
| Keywords | 100 bytes, comma-separated | Version | Yes |
| Description | 4,000 characters | Version | Yes |
| Promotional text | 170 characters | Version | **No**, can change any time |
| What's new | 4,000 characters | Version | Yes (not shown on the first version) |
| Support URL, privacy policy URL | required | Version / app info | |
| Screenshots | 1 to 10 per device size and language | Version | Yes |
| App preview video | up to 3 per device size and language | Version | Yes |

Keywords are measured in **bytes**, so accented and non-Latin characters use more of the 100.

## Step 1: read what is there

```sh
asc --read-only localizations list --app APP_ID --version "1.2.0" --output table
asc --read-only localizations list --app APP_ID --type app-info --output table
asc --read-only metadata pull --app APP_ID --version "1.2.0" --dir ./metadata
```

`metadata pull` writes the current listing into local files under `./metadata`. Working on files is easier to
review and diff than one-off commands. Commit the folder so the user has history.

## Step 2: draft the words

Work with the user, one field at a time. What each field is for:

- **Name:** the brand plus, if room allows, the core job ("Brand: Habit Tracker"). Name, subtitle and keywords are
  the fields that count for App Store search.
- **Subtitle:** the outcome in plain words, not a slogan. Use search terms that are not already in the name.
- **Keywords:** single words separated by commas with **no spaces** after the commas. Do not repeat words already
  in the name or subtitle, do not add the word "app" or category names, and do not use competitor brand names
  (Apple rejects that). Singular is usually enough.
- **Description:** the first two or three lines show before "more", so lead with the outcome and who it is for.
  Then the core features as short lines, then subscription terms if the app sells subscriptions (price per
  period, that it renews automatically, how to cancel, plus links to terms of use and privacy policy).
- **Promotional text:** current news or an offer. It can be changed without a new version, so it is the place for
  timely copy.
- **What's new:** what changed, in user language. "Bug fixes" alone wastes the space.

Check every length before going on. The local check is read-only:

```sh
asc --read-only metadata validate --dir ./metadata
asc --read-only metadata keywords audit --app APP_ID --version "1.2.0"
```

Add `--subscription-app` to `metadata validate` if the app sells subscriptions; it then checks for the extra
fields subscription apps need.

## Step 3: push the words

**STOP.** Show the final text for each field. Then either apply the whole folder (preview first):

```sh
asc metadata push --app APP_ID --version "1.2.0" --dir ./metadata --dry-run
asc metadata push --app APP_ID --version "1.2.0" --dir ./metadata
```

or change single fields:

```sh
asc localizations update --app APP_ID --type app-info --locale en-US --subtitle "Build habits that stick"
asc localizations update --version VERSION_ID --locale en-US --keywords "habit,tracker,routine,streak,goals"
asc localizations update --version VERSION_ID --locale en-US --promotional-text "New: weekly reviews."
```

`VERSION_ID` comes from `asc --read-only versions list --app APP_ID`. By default `metadata push` only touches
localizations; never add `--allow-deletes` without a clear yes, because it removes what is missing locally.

## Step 4: screenshots

### Sizes

Ask asc which display types and pixel sizes it accepts (read-only, local):

```sh
asc screenshots sizes
asc screenshots sizes --all --output table
```

From Apple's specifications (portrait):

- iPhone 6.9-inch class (Dynamic Island, large): 1260 x 2736, 1290 x 2796 or 1320 x 2868. If missing, Apple
  scales the 6.5-inch set.
- iPhone 6.5-inch class (Face ID, large): 1242 x 2688 or 1284 x 2778. Required for iPhone apps when the 6.9-inch
  set is not provided.
- iPad 13-inch: 2048 x 2732 or 2064 x 2752. Required if the app runs on iPad.
- PNG or JPEG, **no transparency or alpha channel**, 1 to 10 per set.

asc also warns that, from April 2027, apps built with the iOS 27.1 SDK or later need iPhone Duo screenshots
(display type `APP_IPHONE_DUO`). Check `asc screenshots sizes --display-type "APP_IPHONE_DUO"` if that applies.

### What to put on them

- The first two or three screenshots matter most; most people never swipe further. Make the first one the
  promise: one short headline of the outcome, plus the screen that delivers it.
- One idea per screenshot, with a large readable headline (readable at search-result size).
- Show the real app screens. Never show features the app does not have.
- Keep the order of a story: problem or promise, core feature, proof or result, extras.

### Upload

The pixel size of the files must match the `--device-type` you upload to. The commands below use `IPHONE_65`
(the 6.5-inch slot); take the right device type and its accepted sizes from `asc screenshots sizes` before you
export the images.

Put the files in a folder per language and device, named in display order (`01.png`, `02.png`, ...). Validate,
preview, then upload after approval:

```sh
asc screenshots validate --path ./screenshots/en-US/iphone --device-type IPHONE_65
asc screenshots upload --app APP_ID --version "1.2.0" --locale en-US --path ./screenshots/en-US/iphone --device-type IPHONE_65 --dry-run
asc screenshots upload --app APP_ID --version "1.2.0" --locale en-US --path ./screenshots/en-US/iphone --device-type IPHONE_65
```

To swap out an existing set, the command needs `--replace --confirm`, which deletes the old screenshots first.
**STOP** and say that before running it. Check the result with `asc --read-only screenshots list --app APP_ID --version "1.2.0"`.

## Step 5: app preview video (optional)

Apple's rules for iPhone previews: 15 to 30 seconds, H.264 `.mov`, `.m4v` or `.mp4` (or ProRes 422 HQ `.mov`), at
most 30 frames per second, 886 x 1920 portrait for the large iPhone classes, up to 3 per device size and language.
The video must show the app itself (screen captures of the app in use), not a generic ad.

Good previews open on the app's best moment in the first seconds, work with the sound off (the store autoplays
muted), and end on the core screen rather than a logo card.

Upload needs the version localization ID from `asc --read-only localizations list --app APP_ID --version "1.2.0"`:

```sh
asc video-previews upload --version-localization LOC_ID --path ./previews/en-US --device-type IPHONE_65 --dry-run
asc video-previews upload --version-localization LOC_ID --path ./previews/en-US --device-type IPHONE_65
```

**STOP** before the real upload. Check `asc video-previews --help` for `set-poster-frame` to choose the frame the
store shows before playback.

## Step 6: check the whole page

```sh
asc --read-only validate --app APP_ID --version "1.2.0" --platform IOS --check-urls --output table
```

This checks lengths, screenshots, URLs and other review requirements. Then review it as a buyer would, with the
user:

- [ ] Name, subtitle and first screenshot together say what the app does and for whom, in under five seconds.
- [ ] No keyword repeats across name, subtitle and keywords; no competitor names; keywords field near 100 bytes.
- [ ] Description opens with the outcome; subscription terms and links are present if the app sells subscriptions.
- [ ] Every claim is true today; no prices in screenshots that could go stale.
- [ ] Screenshots show the real app, no transparency, correct sizes, in the intended order.
- [ ] Preview (if any) is 15 to 30 seconds and shows the app in use.
- [ ] Support and privacy URLs open.

## Done when

- `asc validate` passes for the version, and the user has approved every pushed field and file.
- The `./metadata` and screenshot folders are committed, so the next version starts from them.
