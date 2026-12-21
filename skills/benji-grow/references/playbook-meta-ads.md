# Meta ads playbook for apps and subscriptions

A field-tested way to grow an app or subscription product with Meta ads (Facebook, Instagram, Reels, Stories,
Audience Network). It is distilled from an operator who scaled two apps to roughly $20K a month each. Meta's own
creative specs are in the document [playbook-meta-creative-specs](playbook-meta-creative-specs.md), and the creative portfolio method is in
[playbook-awareness-ladder](playbook-awareness-ladder.md).

Use it as the default lens for every Meta decision: check plans against it, and when you choose to go against it,
know why.

## How to use this playbook

1. **Find where you are in the lifecycle**: idea, MVP, account warm-up, attribution, testing (ABO), scaling (CBO),
   fatigue and refresh. Advice that is right at one stage is wrong at another; for example, optimising on an MMP
   on day one usually starves learning.
2. **Run the pre-flight checklist** (at the end) against any plan, campaign or change. Fix every item that fails.
3. **Answer in numbers.** The core question never changes: does $1 of spend come back as more than $1, at what
   CPA, and how much room is there before the economics break?
4. **If you build tooling** (launchers, dashboards, rules), encode these rules as editable defaults: spend-based
   kill rules, 20% per 48 hours budget steps, one ABO test and one CBO scale campaign, baseline-CPA comparisons,
   fatigue alerts.
5. **Check the awareness ladder** whenever creatives or test waves are involved: one deliberate ad per awareness
   level, no cosmetic near-duplicates, and no single ad carrying the account. See the document
   [playbook-awareness-ladder](playbook-awareness-ladder.md).

## 1. The mental model: Meta is a prediction engine, not a targeting tool

- Every time someone opens Facebook or Instagram there is a real-time auction. The winner is not the highest
  bidder. It is the ad Meta predicts will create the most value for that impression: the probability the person
  takes your optimisation event, times the value of that event, balanced against user experience.
- Delivery is a funnel of models. From millions of eligible ads, a fast model shortlists about a thousand, a heavier
  model ranks about ten, and the auction picks one. Your ad has to look like a likely winner to those models, and
  the models learn from outcomes.
- **The event you optimise for decides what Meta learns.** Optimise for installs and it learns who installs;
  optimise for trials or purchases and it learns who pays. Those are different people. A shallow event can make
  Meta very good at finding cheap users who never pay. Default to the deepest event that still fires often enough
  (trial start, purchase or subscribe over install). Move shallower only when volume is too low for learning.
- **Your creative is your targeting.** Broad targeting (all ages, all genders, no interests) with an extremely
  specific creative usually beats stacked interests. The visuals, language, hook and early engagement tell Meta who
  the ad is for. The target person should think "this is literally for me". Do not use targeting settings to
  rescue a vague creative.

## 2. Start with a market that already pays (idea stage)

- Pick a niche where at least one app already makes about $100K or more a month (check an app intelligence tool
  such as Sensor Tower). It proves the problem exists, people download apps for it, and some of them pay.
- Do not invent demand; take a slice of existing demand. Study why the leader works: the problem, the user, the
  positioning, the monetisation, and the moment people pay.
- Then change the angle, not the category. Make the same core product specifically for one group (a habit tracker
  for men building discipline; a quit-a-habit app built around one faith or culture). Make an existing solution
  feel far more specific.
- Copy why it works, never the assets: no cloned branding, code, graphics or screens.
- Competition is a good sign. It means money is already being spent in that market.

## 3. Build fast (MVP stage)

- Aim for about one week to an MVP. It only has to deliver the core value well enough that a real user can
  download it, understand it, use it and pay.
- Must-haves before ads: the core experience, clear onboarding, a solid paywall, and analytics plus attribution
  wired correctly. Everything else waits for data.
- Loop: build, launch, collect data, improve. Speed buys more attempts; ten tested ideas beat one perfect guess.

## 4. Warm up a brand-new ad account (first 3 to 5 days)

Meta knows nothing about a fresh account. Do not open with a pile of untested conversion ads.

1. Run an **Engagement** campaign first. Sell nothing.
2. Use simple, harmless static images that people naturally react to (puppies, babies and similar). In the source
   example, about $37 bought about 2,400 post engagements at about $0.02 each.
3. Let it collect positive engagement for **3 to 5 days**.
4. Then switch on the real app creatives and optimise for the conversion event you care about.

Why: the first history an account, page and ads build should be healthy delivery and positive interactions, not
ignored or hidden ads. Opening with weak conversion ads, flipping campaigns on and off, and making aggressive edits
sends messy signals. That raises the risk of rejected ads, higher CPMs, throttled delivery and, if it keeps up,
restrictions.

Be honest about the limits: warm-up is not a loophole, and it will not make a bad app or creative profitable. It
is starting on the right foot, and it costs only a few days.

## 5. Attribution: SDK first, MMP alongside, MMP campaigns later

- **Step 1, Meta SDK:** implement it with the key conversion events (install, trial start, purchase or subscribe)
  and run SDK-optimised app campaigns straight away.
- **Step 2, an MMP in parallel** (for example AppsFlyer, Adjust or Singular): it collects conversion data and
  history while the SDK campaigns run.
- **Step 3, move to MMP-optimised campaigns** once the MMP has enough conversion volume. Starting on the MMP from
  day one usually starves learning.
- It is not SDK *or* MMP: the SDK gets you moving; the MMP gives better attribution later. In Ads Manager, each
  event's integration method (Facebook SDK or the MMP) is chosen per app under the app's integrations.
- For web funnels and SaaS the equivalent is Pixel plus Conversions API first, then server-side events with
  deduplication and value.

## 6. Campaign structure: ABO finds winners, CBO scales them

- Objective for apps: **App promotion** (installs or app events). Warm-up uses Engagement.
- **ABO (ad set budget) is for testing.** You control spend per ad set, so every new concept gets a fair test. The
  goal is finding creatives that convert profitably, not scale.
- **CBO (Advantage+ campaign budget) is for scaling.** Move proven winners into a campaign-budget campaign and let
  Meta move money to what it expects to perform.
- Keep it simple: one testing campaign, one scaling campaign. Keep testing new creatives in ABO, promote winners to
  CBO, kill what stops working, keep feeding new winners in. The simpler the structure, the easier it is to see
  what makes money.

## 7. Creative testing

- **Test genuinely different concepts first,** not five tweaks of one ad: different hooks, angles, formats, visuals,
  problems, personas. Untested means unknown; the ad you think is weakest often wins.
- **Starting volume:** about **5 ads per ad set at $20 to $50 a day** per ad set.
- **Judge by spend, never by days.** $100 in three days and $10 in three days are different tests. Set account
  baselines and compare each ad after it has spent enough. A useful default: at least 1 to 2 times the target CPA
  before calling a loser, about 3 times before calling a winner. Tune it per account.
- **CPA is the deciding metric** (cost per install, trial or purchase, whichever you optimise). CTR, CPC, hook rate
  (3-second views divided by impressions) and CPM matter less. Use them to diagnose *why*: not stopping the scroll,
  or not converting after the click.
- **Winner:** spent enough and beating the baseline CPA. Mark it as a potential winner.
  **Loser:** clearly worse than baseline after enough spend. Kill it.
- **The expensive thought:** "let it run a couple more days to see if it turns into a winner." When you catch
  yourself thinking it, the answer is usually already obvious. Kill it.
- **Variations vs new concepts:** once a winner appears, test variations that keep the core idea but change the
  hook, opening visual, font, colour or execution. If variations keep failing, go back to new concepts; if new
  concepts keep failing, go back to variations of proven winners. Follow the data, not a fixed ratio.
- **Raise the testing bar as you scale.** A winner at $100 a day may not hold at $1,000 a day. At each new spend
  level, testing budgets and the creative pipeline have to grow with it.
- **Not every ad will spend,** and that is fine. Meta concentrates budget on what it predicts will work. Force spend
  (minimum spend controls) only when you truly need every concept tested.

## 8. Scaling

- **Vertical:** raise a winning ad set's budget by about **20% every 48 hours** while it keeps absorbing spend
  ($500, then $600, and so on). CPA wobbles during increases because Meta has to find new people. Judge where CPA
  **settles** after the budget stops moving, not the day after each bump. Do not ignore the economics, but do not
  panic over one-day spikes either.
- **Horizontal:** when vertical increases keep breaking CPA at a spend level, stop forcing it. Find more winners
  (variations and new concepts) and run them side by side, for example two winners at $1,000 a day each instead of
  one at $2,000. Same total, less strain on any one creative.
- Use whichever the account responds to, and usually both: steadily grow the strongest winners while always
  testing the next ones. The goal is not one ad spending without limit; it is more total profitable spend.

## 9. Creative fatigue

- Every winner fatigues. As more of the audience has seen it, CPA rises, CTR falls, frequency climbs and spend gets
  harder to deliver.
- Extend a tiring winner by changing the hook, visual, font, colour or opening while keeping the core idea.
- **Always be testing replacements while the current winners still work,** not after they die.

## 10. The operator mindset (what actually decides success)

1. **Stoicism:** daily numbers swing, and most of it is variance. Zoom out, look at enough data, decide whether
   something really changed, then act. Stay rational when the numbers are emotional.
2. **Persistence:** losing money on bad tests is the tuition. The people who win adjust and keep going until
   mistakes turn into pattern recognition.
3. **Speed:** shorten idea to action to feedback. More shots on goal find more winners. Do not overthink easily
   reversible decisions.
4. **Consistency:** keep making the next ad after the last few failed, keep reviewing the funnel, keep shipping
   small fixes. Boring repetition is the moat.
5. **Strategy:** think moves ahead. While a creative works, plan what happens at a higher budget. Know how much CPA
   headroom exists before the unit economics break. Have a replacement in testing before a winner fatigues. If
   retention is weak, fix the product before buying more users.

Start small, with the goal of learning: what people respond to, where the funnel leaks, and better economics
before more spend.

## Pre-flight checklist (run it against any Meta plan or change)

- [ ] **Market:** is there a proven paying market (a competitor at about $100K or more a month)? What is your
  specific angle?
- [ ] **Funnel ready:** core value, onboarding, paywall, analytics and attribution all working?
- [ ] **Account:** new or cold? Then warm up with an Engagement campaign for 3 to 5 days first.
- [ ] **Event:** optimising for the deepest event with enough volume (trial or purchase over install)?
- [ ] **Attribution:** SDK (or Pixel plus Conversions API) live now; MMP collecting; MMP optimisation only once it
  has volume?
- [ ] **Structure:** one ABO testing campaign and one CBO scaling campaign, nothing more yet?
- [ ] **Targeting:** broad, with the creative doing the targeting?
- [ ] **Awareness ladder:** at least one genuinely different ad per awareness level; no near-duplicates; no single
  ad carrying the account (see playbook-awareness-ladder)?
- [ ] **Creatives:** genuinely different concepts (about 5 per ad set at $20 to $50 a day), built to Meta's specs and
  safe zones (see playbook-meta-creative-specs)?
- [ ] **Rules:** kill and promote decisions based on spend against baseline CPA, never on days running?
- [ ] **Scaling:** budget steps of about 20% per 48 hours, judged on where CPA settles; horizontal scaling when
  vertical stalls?
- [ ] **Pipeline:** replacements already in testing before the current winners fatigue?
- [ ] **Economics:** target CPA and maximum CPA known from LTV and payback, so you know the headroom?

## Metrics glossary

- **CPA** = spend divided by optimisation events (CPI for installs). The primary decision metric.
- **ROAS** = revenue divided by spend. For apps, use proceeds (after store fees) and cohort-aged windows (D7, D30).
- **Hook rate** = 3-second video plays divided by impressions. **Hold rate** = ThruPlays (or 15-second views)
  divided by 3-second plays.
- **CTR (link)** = link clicks divided by impressions. **CPM** = cost per 1,000 impressions. **Frequency** =
  impressions divided by reach.
- **Paywall rate and initial conversion rate** (in the app): the share of new users who see the paywall, and the
  share who start a trial or buy. Read them together with CPA: a cheap install that never reaches the paywall is
  not cheap.
- **Diagnose by layer:** CPM (auction and audience), hook rate and CTR (does the creative stop the scroll?),
  install or click-to-trial (store page and onboarding), trial-to-paid (product and paywall).
