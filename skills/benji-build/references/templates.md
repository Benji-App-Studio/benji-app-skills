# The starter apps

30 finished native iPhone apps (SwiftUI, iOS 26, Swift 6), one per niche, plus `base`, the empty starting point (onboarding, a hard paywall with `$rc_weekly` and `$rc_annual`, Settings). All of them run offline with a practice purchase built in, so the whole app can be clicked through before any key exists.

Copy one into the user's own folder with `scripts/start_app.py` (never edit the templates checkout itself). `Folder` is the name the script takes.

| Folder | App | Niche | Paywall | Packages the paywall loads (`trial`: days of free trial) | System permissions |
|---|---|---|---|---|---|
| `affirmations` | Marigold | Daily affirmations | soft | `$rc_annual` (trial 3) | PhotoLibraryAdd |
| `baby-tracker` | Nestling | Baby tracker | soft (a 7-day trial runs inside the app, then it turns read-only) | `$rc_weekly`, `$rc_annual` (trial 7) | none |
| `brain-training` | Brightwit | Brain-training mini-games | soft | `$rc_weekly` (trial 3), `$rc_annual` | none |
| `breathwork` | Ebbly | Breathing exercises | hard | `$rc_annual` (trial 7), `$rc_monthly` | HealthShare, HealthUpdate |
| `calorie-counter` | BiteCount | Calorie counter | soft | `$rc_annual`, `$rc_monthly`, `family_annual`, `offer_annual` | none |
| `coloring-book` | Inkbloom | Coloring book | soft | `$rc_weekly` (trial 7), `$rc_annual` (paid intro offer, 30 days) | PhotoLibraryAdd |
| `daily-planner` | Dayline | Daily planner | soft | `$rc_annual` (trial 3), `$rc_monthly`, `$rc_lifetime` | none |
| `dog-training` | Goodpup | Dog training | soft | `$rc_weekly` (trial 3), `$rc_three_month`, `$rc_six_month`, `$rc_annual` | LocationWhenInUse |
| `expense-tracker` | Tallyo | Budget and expense tracker | soft | `$rc_lifetime` | none |
| `face-yoga` | Supple | Face yoga and skin diary | soft | `$rc_weekly` (trial 3), `$rc_three_month` (trial 3) | Camera |
| `fasting-timer` | Lean Hours | Intermittent fasting timer | soft | `$rc_annual`, `$rc_three_month`, `$rc_monthly`, `offer_annual` | none |
| `flashcards` | Recallo | Flashcards | soft | `$rc_monthly`, `$rc_annual` (trial 3), `$rc_lifetime` | none |
| `focus-timer` | Deepflow | Focus timer | soft | `$rc_monthly`, `$rc_annual`, `$rc_lifetime` | none |
| `gratitude` | Thankly | Gratitude journal | soft | `$rc_annual` (trial 7), `$rc_monthly` | Microphone |
| `habit-tracker` | Daily Dots | Habit tracker | soft | `$rc_annual` (trial 7), `$rc_weekly` | none |
| `home-workout` | Rally | Seven-minute workouts | soft | `$rc_annual` (trial 7), `$rc_weekly` | HealthShare, HealthUpdate, PhotoLibraryAdd |
| `kegel` | Holdfast | Kegel / pelvic floor trainer for men | soft | `$rc_monthly`, `$rc_six_month`, `yearly_offer` | none |
| `migraine-diary` | Hushday | Migraine and headache diary | soft | `$rc_monthly`, `$rc_annual`, `annual_trial` (trial 7) | none |
| `mood-journal` | Daymood | Mood journal | soft | `$rc_weekly` (trial 7) | PhotoLibraryAdd |
| `period-tracker` | Petalday | Period tracker | soft | `$rc_annual` (trial 7), `$rc_weekly` | none |
| `quit-habit` | Clearstreak | Quit smoking / vaping / drinking | soft | `$rc_three_month`, `$rc_annual` (trial 3), `$rc_lifetime` | PhotoLibraryAdd |
| `reading-log` | Shelfmark | Reading log / book tracker | soft | `$rc_monthly`, `$rc_annual`, `$rc_lifetime`, `offer_annual` | PhotoLibraryAdd |
| `retro-camera` | Grainbox | Retro film camera and photo lab | soft | `$rc_weekly` (trial 3), `$rc_annual` | Camera, PhotoLibraryAdd |
| `sketchbook` | Quire | Sketchbook | soft | `$rc_weekly` (trial 7), `weekly_direct`, `$rc_annual` (trial 7), `annual_direct` | PhotoLibraryAdd |
| `sleep-sounds` | Nightmix | Sleep sounds | soft | `$rc_annual` (trial 7), `$rc_monthly`, `$rc_weekly` | none |
| `step-counter` | Stridely | Step counter | hard | `$rc_annual` (trial 7), `$rc_monthly` | HealthShare, LocationWhenInUse, Motion |
| `stretching` | Lithe | Stretching and mobility | soft | `$rc_annual` (trial 7), `$rc_monthly` | Camera, HealthShare, HealthUpdate, PhotoLibrary |
| `tuner` | Tonic | Guitar, bass, ukulele and violin tuner with lessons and chord tools | soft | `$rc_weekly` (trial 3), `$rc_annual` | Microphone |
| `water-reminder` | Sipwell | Water reminder | soft | `$rc_lifetime`, `$rc_annual` (trial 7) | none |
| `workout-log` | Setlog | Workout log | soft | `$rc_weekly`, `$rc_annual` (trial 7) | none |

**Paywall:** `soft` has a close button and a free version behind it; `hard` has neither. **Packages** are the exact RevenueCat package ids in the default offering (entitlement `pro`); every one of them needs a product, or that plan won't show. Prices in the code are samples for the practice purchase only: real prices come from App Store Connect. An app that reads Apple Health also needs the HealthKit capability on its App ID; Xcode's automatic signing adds it. Notifications are asked for inside the app and need no entry here.

## What each one does

- **Marigold** (`affirmations`): A full-screen feed of themed cards; topics weighted by a 24-step quiz; themes, alternate icons, reminders and a widget, all offline
- **Nestling** (`baby-tracker`): A nest that is the baby's day: every feed, sleep and diaper is woven in at its hour; one-tap sleep, a nursing timer, reminders, Trends, and a page for the parent, fully offline
- **Brightwit** (`brain-training`): Six one-minute games (memory, speed, attention, maths, words, logic) with Pip the fox, daily workouts and streaks, self-checks, skill radar and achievements, all offline
- **Ebbly** (`breathwork`): You breathe with a small concertina: it opens, holds and closes with your breath and sounds while it moves; 12 patterns and 4 sets drawn as folded strips, six printed papers; each session punches a hole in a card book that plays your week as a tune; a hard paywall with a free trial, all offline
- **BiteCount** (`calorie-counter`): Your day is a donut: every food takes a bite, and a small strawberry walks along the rim
- **Inkbloom** (`coloring-book`): Tap an area and the paint stops at the lines; eight brushes painted in Core Graphics; 32 checked pages, photo import, everything saved on the phone
- **Dayline** (`daily-planner`): Your day is a washing line: each thing hangs on it as a cloth, birds sit where you are free, and done things are folded onto a shelf; type a thing in one go, turn a wheel when you run late, and a basket for what has no time yet
- **Goodpup** (`dog-training`): Biscuit the puppy walks you through a quiz, then along a sand trail of short lessons and commands; a real clicker, a trainer that fills his bowl with treats, walks on a map, a stamped training passport, a care calendar and calming sounds, fully offline
- **Tallyo** (`expense-tracker`): Every budget is a paper envelope: its banknotes show what is left, spending takes one out, and a new month fills them all again
- **Supple** (`face-yoga`): Mira, a gouache coach, breathes with every rep; pick areas on a face; progress photos stay on the phone
- **Lean Hours** (`fasting-timer`): Every fast is a candle as tall as its hours: hold to light it, the room goes dark, and when it is out the kitchen opens; Pip the otter sits at the table with you
- **Recallo** (`flashcards`): Decks as printed boxes on shelves: your own cards with pictures and fifteen starter decks we wrote, scheduled with on-device SM-2 spaced repetition. Swipe or tap Not quite / Got it, type the answer, listen, see what comes back this week, CSV in and out, fully offline
- **Deepflow** (`focus-timer`): Turn a kitchen-timer dial to set the minutes; it unwinds while you work
- **Thankly** (`gratitude`): A pastel-paper journal with daily prompts, photos and streaks; affirmation decks and your own folders with a player and on-device voice recording; Daily Zen quotes and notes; vision boards of your own photos with a slow reel; date-unlocked challenges; local reminders; 9-step onboarding and a soft paywall with a trial timeline
- **Daily Dots** (`habit-tracker`): Every habit is a print made of ink dots: a done day rolls one day of ink on the paper, twenty days make a print for your wall, and a missed day takes nothing away; Dot, a drop of ink, does the printing
- **Rally** (`home-workout`): Bodyweight circuits with a drawn partner (Juno or Remy) who demonstrates and calls out every move; a plan from a 14-step onboarding, streak hearts, optional Apple Health saving, all offline
- **Holdfast** (`kegel`): A dark forge with bronze-statue art; a 15-step quiz with before/after; daily plan timeline; a full-screen player whose ember pulse closes for every squeeze, with haptics; bundled articles and FAQ; soft paywall (no trial) plus a 60%-off countdown offer
- **Hushday** (`migraine-diary`): A dusk-teal diary with a flat-illustrated character; a quick-step attack log with a pain face and a tappable drawn head; records calendar coloured by pain; Swift Charts reports; a doctor PDF made on the phone; local medication follow-ups; soft paywall with a 7-day trial
- **Daymood** (`mood-journal`): Five clay faces, a small plant that grows with the days you show up, a daily routine, twelve tests, a sea that breathes with you, and a year in pixels
- **Petalday** (`period-tracker`): Every cycle is one flower and every day a petal: a new period lets the old petals fall, and the flower is pressed into your herbarium; Posy shows ten poses
- **Clearstreak** (`quit-habit`): A living sky that clears with every smoke-free day, a running counter, money kept, guided breathing for cravings
- **Shelfmark** (`reading-log`): Warm paper and a hedgehog mascot; books added by hand with a cover photo, a full-screen session timer with a wrap-up, goals, streak, Swift Charts stats, leaves that buy colour looks; soft paywall plus a one-time offer
- **Grainbox** (`retro-camera`): Four drawn cameras: the shutter closes, the print comes out and develops with a hand-tuned film; 12 films, light leaks and print borders from a Core Image colour-cube engine; collages and mixes; prints stay on the phone
- **Quire** (`sketchbook`): A shelf of journals with painted covers; a PencilKit page with eight tools, palettes, photos under the ink and edge-swipe page turns; daily prompts, workbooks, image and PDF export, all on the phone
- **Nightmix** (`sleep-sounds`): Mix eight real sounds; a slow mesh of coloured light takes the colours of the mix
- **Stridely** (`step-counter`): A step ring that fills toward your goal, charts by day, week, month or year, GPS workouts, hexagon award badges and personal challenges, all from the phone's own pedometer or Apple Health, fully offline
- **Lithe** (`stretching`): A drawn coach (Noa) in one room whose light follows the hour; eight questions, a first stretch and a plan that rolls out as a mat; classes where she moves in each pose, guides you with a calm recorded voice and gives you time to get there; every class weaves a stripe into your own mat; day-by-day programs and a 30-day splits challenge; progress photos and milestones on the phone; optional Apple Health saving; soft paywall with a free trial and its real dates
- **Tonic** (`tuner`): A dark neon stage with painted instruments; a 4-slide onboarding with an instrument grid and mic prompt; a live needle tuner with on-device pitch detection, 7 instruments and 26 tunings, and in-tune haptics; six guitar courses that listen as you play; metronome, an 84-chord library and a chord memory game; soft paywall with a 3-day trial timeline
- **Sipwell** (`water-reminder`): Your phone is the glass: every drink is poured in, the water on the screen rises, and a friend floats on it
- **Setlog** (`workout-log`): A gym plan built from your answers, a fast set table with a rest dock, and a rank for every lift

## Who each one is for

The same labels are in `data/templates.json` as `audience`, `tags` and `ready`. Match the user's idea with `tags` and `audience`.

| Folder | For | Tags | Ready |
|---|---|---|---|
| `affirmations` | People who want a short positive message each day to feel calm and confident. | affirmations, mindset, wellness, daily, widget | no |
| `baby-tracker` | New parents who log the feeds, sleep and diapers of a baby. | baby, parents, health, tracker, log | yes |
| `brain-training` | Adults who want short daily games that exercise memory, attention and speed. | games, brain, memory, daily, streaks | no |
| `breathwork` | People who use guided breathing to relax, focus or sleep. | breathing, wellness, relaxation, timer, health | yes |
| `calorie-counter` | People who count calories and macros to lose weight or keep it stable. | calories, nutrition, diet, health, tracker | yes |
| `coloring-book` | Adults and children who relax when they color pictures on a phone. | coloring, art, relaxation, creative, kids | no |
| `daily-planner` | Busy people who plan each day on a timeline. | planner, productivity, schedule, tasks, calendar | yes |
| `dog-training` | Dog owners, most of them with a new puppy, who train the dog at home. | dogs, pets, puppy, training, lessons | yes |
| `expense-tracker` | People who plan a budget and want to see what is left of it. | budget, money, finance, expenses, tracker | yes |
| `face-yoga` | People who do face exercises and keep a photo diary of their skin. | face, skincare, beauty, exercise, wellness | no |
| `fasting-timer` | People who do intermittent fasting and time each fast. | fasting, diet, weight, health, timer | yes |
| `flashcards` | Students and language learners who memorise facts with cards. | flashcards, students, study, learning, languages, memory | yes |
| `focus-timer` | Students and desk workers who work in timed focus sessions. | focus, timer, productivity, students, work | yes |
| `gratitude` | People who write down each day what they are thankful for. | gratitude, journal, mindfulness, wellness, daily | no |
| `habit-tracker` | People who build daily habits and want to see their days add up. | habits, tracker, productivity, streaks, daily | yes |
| `home-workout` | Busy people who exercise at home with no equipment. | workout, fitness, exercise, home, health | yes |
| `kegel` | Men who train the pelvic floor with short daily sessions. | kegel, men, health, exercise, timer | no |
| `migraine-diary` | People with migraines or headaches who record each attack and look for triggers. | migraine, headache, health, diary, tracker | no |
| `mood-journal` | People who record their mood each day and write short notes about it. | mood, journal, diary, wellness, mindfulness | yes |
| `period-tracker` | Women who track their cycle and want to know when the next period starts. | period, cycle, women, health, tracker | yes |
| `quit-habit` | People who want to stop smoking, vaping or drinking and count the days without it. | quit, smoking, sobriety, addiction, health, streaks | yes |
| `reading-log` | Readers who log their books, pages and reading time. | reading, books, log, tracker, hobby | no |
| `retro-camera` | People who like photos that look like old film. | camera, photo, filters, retro, creative | yes |
| `sketchbook` | People who draw and sketch on a phone. | drawing, sketch, art, creative, notebook | no |
| `sleep-sounds` | People who fall asleep to rain, noise or other calm sounds. | sleep, sounds, relaxation, audio, wellness | no |
| `step-counter` | People who count their daily steps and walk to stay fit. | steps, walking, pedometer, fitness, health | no |
| `stretching` | People who want to be more flexible or less stiff with short daily routines. | stretching, mobility, flexibility, fitness, health | yes |
| `tuner` | Guitar, bass, ukulele and violin players, most of them beginners. | music, tuner, guitar, instruments, lessons | no |
| `water-reminder` | People who want to drink enough water each day. | water, hydration, reminders, health, tracker | yes |
| `workout-log` | People who lift weights and log their sets, reps and personal records. | workout, gym, strength, fitness, log | yes |

**Ready:** `yes` means the team made a fresh copy with `start_app.py`, built it, started it on an iPhone simulator and went through onboarding, the paywall and each main screen. `no` means the app type-checks, but that run was not done yet. The app can still be used: build it and go through each screen before more work.

## Picking one

- Sample reviews or figures to replace before shipping: `coloring-book`, `face-yoga`, `sleep-sounds`.
- Pick by the niche of the scored idea, not by looks: colours, type, copy and art are all replaceable.
- When two apps fit equally, take the one that is ready.
- No template for the idea? Take the one whose *daily action* is closest (log a number, run a timer, play a routine, write an entry) or start from `base`.
- Two people shipping the same template unchanged will both be rejected as copies or ignored. The angle, name, icon, onboarding questions, copy and screenshots must be the user's own.
