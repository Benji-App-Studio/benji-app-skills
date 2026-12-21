# Onboarding, paywalls, pricing and retention: Design an onboarding that sells

## Design an onboarding that sells

### What onboarding is for
New users have no loyalty and lose nothing by closing the app. So treat onboarding as a product with one job: bring people to the paywall knowing why they came and wanting more. @chhddavid's guide sets the bar at understanding the app and feeling value within 30 seconds.

- Every question you ask should feed something the user sees.
- Every permission request needs a reason, shown before the prompt.
- Anything that can wait until after the paywall should.
- Each screen should either learn something about the user or make their problem clearer to them. Cut the rest.

Friction hurts during use. During the buying decision, though, each step can personalize the plan, ask for a little effort (so walking away feels like wasting it) and tie their problem to your solution, @jakecastilloooo says of Cal AI's flow. Alex Slater calls the effort part the sunk cost fallacy: the more time people have put into something, the less they want to throw it away. His argument: someone who has just spent 10 minutes on personal questions rarely walks away over $15. Without that long flow, he estimates, QUITTR would have stalled near $10K a month.

### Match the length to the pain
- **Low pain** (utilities, productivity, nice-to-haves): go short. Users are interested, not desperate, and each added screen loses some of them. @seraleev uses video onboardings of 4 to 5 steps and deletes apps that open with a long questionnaire.
- **High pain** (weight loss, dating, money, quitting something): go longer. Remind them why they came, make the pain specific, ask questions that show you understand, show their numbers and timeline, and connect your method to their problem. Cal AI's flow ran to about 30 screens. FaceKit's has 26, and the app reportedly passed $50K a month just over a month after launch. QUITTR's ran to more than 20.

@jakecastilloooo says a longer flow sends fewer people to the paywall but lifts conversion by more, and warns that a 30-screen flow on a low-pain app is a fast way to fail. [@maubaron](https://x.com/maubaron/status/2084292214260138473), who backed long flows, now finds shorter usually wins, though it depends on the app. Start from the pain, then test.

> **Example:** Alex Slater tells of a school friend with no tech background who built an app over a weekend. His videos drew tens of thousands of views, but for weeks sales trickled in at $30 to $50 at a time. In mid-June he shipped a much longer, more detailed onboarding. By September his MRR had climbed to about $2,000, enough to quit his job. Slater also coached him on content and creators, so the flow wasn't the only change.

### What to ask, and why

| Question | Example | Why ask it |
|---|---|---|
| Goal | Body goal and timeline (Cal AI) | Shapes the plan; restate it on the paywall |
| Current state | Daily screen time (Opal); a level check (Emma) | The "before" in a before/after |
| Symptoms | Brain fog, low motivation (QUITTR) | Shows you understand; reuse them in the plan |
| Habits and limits | Routine, time available | Makes the plan believable |
| Their reason | Why it matters, in their words | Commitment: @rossark0 says alarms labeled with a reason retain 2x in his alarm app |
| Something personal | Naming your cat, your mood (Catzy) | Makes the app feel like theirs |
| Segment | Age, occupation (Opal) | Tailors setup and ads. Ask only if you'll use it |
| Source | Where they heard about you (QUITTR) | Shows which videos and creators bring buyers |

A chat layout (FaceKit) feels less like a form, sliders keep people active, and progress bars make the flow feel finite.

Two answer tricks from QUITTR. Offer choices that cover every case with no gaps, from less than once a week to more than once a day, so everyone can find their answer. And add a decoy, an option almost nobody should pick, such as television when you've never advertised on TV. If the decoy gets the fewest taps, people are answering honestly. Don't add options to look credible, though: QUITTR listed therapists among its sources mainly to seem more serious, which suggests referrals it may not have had.

### Show the product working before the price
This is the most repeated advice in the guide.
- **A demo in the first 10 seconds.** Cal AI's: point the camera at food, see the calories.
- **A taste of the real thing.** @terencepli counts Emma's mini lesson inside onboarding among its biggest wins. Breathwrk lets you try a session at once, and its paywall refers back to it. FocusFlight, built around a pretend flight, lets you pick a real airport and seats before its paywall lists what you'd miss, @matteo_spada notes.
- **A short video before the paywall, not on it.** [@bidah](https://x.com/bidah/status/2053071057737679138) says it builds trust with people burned by empty apps, and it shows the core loop. The minimum is an iPhone simulator recording with a headline and a subheadline. Better is a video that teaches: slowed down, with an oversized pointer, a pause on each key screen and each button highlighted just before the tap. His free Claude skill, create-onboarding-video, builds these from ordered screenshots.

ScreensDesign and Onbo Hub collect real apps' onboarding and paywall screens if you want to study them.

### Persuade without misleading

| Move | Seen in | Honest version |
|---|---|---|
| Trust signals | Opal: star ratings, App of the Day, press | Only what you really have |
| A score to fix | Breathwrk's stress score; Opal's 31 years of life lost to screens, 9+ to win back | Built from their answers, with a method you can explain |
| Pain, then hope | QUITTR: what the habit costs, then a path out | Accurate, sourced facts; blame the problem, not the person |
| A picture of the future | Breathwrk's day 1 to day 7 graph; Catzy's you in 4 weeks | Realistic, not a promise |
| A plan built while they wait | Breathwrk's and Opal's loading screens | The plan really uses their answers |
| A small commitment | Opal's fist-bump tap; Catzy's hold-to-sign contract | Playful, never guilt |
| Authority | An app in a @matteo_spada teardown cites Harvard medical sources and claims goals 4.2x faster | Real sources, real data behind every multiplier |
| Sell the result | Breathwrk sells the drop in your stress score, not the technique | A result users can actually reach |

Small apps use these too: Breathwrk reportedly makes about $50K a month from under 5K monthly downloads, per @adriamatz, and Catzy, a bootstrapped app modeled on Finch, makes $35K a month, according to [@pixclipper](https://x.com/pixclipper/status/2076420511899214301). Commitment screens have mixed results. Emma's did nothing, @terencepli says, while other founders told him theirs doubled conversion. Test them.

### A high-pain flow, screen by screen
Alex Slater credits QUITTR's onboarding, more than 20 screens long, for most of the app's success. In order:
1. **Welcome:** a small card, so new users feel they joined something and earned a reward the moment they open the app.
2. **Questions:** about 8 personal ones, plus where they heard about the app.
3. **Analysis:** a loading screen while the answers are "processed".
4. **Symptoms:** a checklist (brain fog, low motivation) so they feel understood.
5. **The problem:** a few slides on how the habit works and what it costs, framed so the habit gets the blame, not the person.
6. **The way out:** proof that recovery is possible, then what the app offers (tools, a community), benefits and stories from users.
7. **Goals:** they pick what they want to change, which ties those goals to the app.
8. **Referral code:** for creator campaigns. Slater says spikes in video views showed which creators worked anyway.
9. **Rating request:** see the next section for why this one is risky.
10. **Encouragement:** a card with their name on it.
11. **Plan:** a custom plan with a quit date 90 days out.
12. **Recap:** one scrolling page of everything they entered, then the paywall.

The contrast does the selling: first the cost of the problem, then the way out. Slater says the flow set out to make people feel bad about the habit before offering hope. He regrets the analysis screen, which showed the same static result to everyone until users caught on; he'd build a real one today. Keep the contrast without the shaming: make every claim about the problem accurate and sourced, health claims above all, and make the plan really use the answers.

To adapt it, list 4 drawbacks of the problem and their mirror-image benefits. For a healthy-eating app, Slater picked weight gain, breakouts, feeling sluggish and brain fog against a lean body, clear skin, energy and a clear mind. Then write 6 to 8 questions: how often do you eat out, how do you feel after an unhealthy meal, why do you want to eat clean, what's your goal. He gave his AI coding agent screenshots of his current flow and of QUITTR's, plus his lists, and had it rebuild the onboarding. Here is a safer version of that brief.

**Onboarding rebuild prompt**
```prompt
Rebuild my app's onboarding.
Attached: (1) screenshots of my current onboarding, (2) screenshots of a reference onboarding whose structure I want to follow.
Follow the reference's order and pacing only. Don't copy its text, graphics or exact layout. Use my app's own colors, fonts and voice.
Screens, in order:
1. Welcome card: ______
2. Questions, one per screen, with options that cover every case: ______
3. A short loader that really builds the plan from the answers
4. Symptoms checklist: ______
5. What the problem costs (accurate facts, with sources): ______
6. The way out: benefits and what the app does: ______
7. Goals to pick: ______
8. Plan reveal with a realistic goal date based on the answers
9. Recap of their answers, then the paywall
Log an analytics event on every screen. When you're done, run the app and go through the whole flow to check that it works.
```

### Permissions, email and ratings
Show a short explainer before each iOS permission prompt, as Opal does. Marketing notifications need disclosure, opt-in and an in-app opt-out, @frederickjames notes. Ask for an email once people have invested something; Catzy slots its notification and email asks between questions and animations.

For ratings, @maubaron says his app, with 22,000+ reviews at 4.9 stars, asks right after its aha moment (when a user first feels the value), at the end of onboarding and again 24 hours later for paying users. @zzwitz, in the post @maubaron was quoting, says first-launch asks get median ratings of about 3.0–3.5, against 4.5+ after a value moment. Alex Slater goes earlier still and asks before people have used the app, since some will tap 5 stars just to move on. He credits that with about 60,000 five-star reviews for QUITTR and says a big review count makes new visitors trust the app. Skip that: a rating from someone who hasn't used the app tells future users nothing, and @jakecastilloooo says Apple has been cracking down on rating prompts inside onboarding. Ask after a real win, use Apple's built-in prompt and never reward reviews. [The App Store guide](../../benji-launch/references/app-store-overview.md) covers ratings.

### After the paywall
Opal follows payment with a welcome video, a quick explanation of how the app works and an invite-friends feature. Before people leave on day one, set up tomorrow: their first task, a reminder time, a widget.

### Find the drop-offs
Log an event on every screen and read completion screen by screen. Then check who reaches the core action, returns the next day and the next week, and pays. Slice by cohort (users who share a trait or start date). [@Jibran_05](https://x.com/Jibran_05/status/2079269941857919222), whose 2025 Wrapped hit #1 overall on the App Store, found completion was much higher on newer iPhones because photo processing overwhelmed older ones; redesigning the loading screens lifted it sharply. Then use the app like a stranger (fresh account, permissions denied, quit halfway) and give it to a few friends with no instructions, noting where each one stalls. An opted-in notification the next day can bring back people who quit.

**Onboarding script outline**
```text
ONBOARDING SCRIPT OUTLINE
App: ______   Pain level: low / high
Short flow (low pain): steps 1, 3, 4, 8, 14, 15
Long flow (high pain): all steps; every screen must earn its place

1. PROMISE: one outcome in the user's words: "____ without ____."
2. PROOF (optional): real ratings, awards or press only
3. DEMO: the magic moment in under 10 seconds (video or tappable)
4. GOAL: "What do you want to change?" Reuse it in the plan and paywall
5. CURRENT STATE: baseline numbers you will show back later
6. HABITS AND LIMITS: time available, routine, obstacles
7. THEIR REASON: "Why does this matter to you?" Save it, show it later
8. FIRST WIN: they use the core feature once (scan, lesson, result)
9. PAIN MIRROR (high pain only): symptoms, honest numbers on what the problem costs, then the way out
10. PERMISSIONS: explainer screen first, then the iOS prompt.
    If you'll send marketing notifications, say so and ask for opt-in.
11. EMAIL OR ACCOUNT (only if needed): "Save your plan so you keep it."
12. PLAN BUILD: short loader that really builds the plan from answers
13. PLAN REVEAL: their numbers, their timeline, their first step, a recap of their answers
14. PAYWALL: goal restated + 2-3 plans + trial timeline + "Cancel anytime"
15. AFTER PAYMENT: welcome, tomorrow's first action, reminder time

Track on every screen: viewed, completed, time spent, drop-off.
```
