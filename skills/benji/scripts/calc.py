#!/usr/bin/env python3
"""Benji's ten calculators. Python 3.9+, nothing to install.

  calc.py list                          every calculator
  calc.py help money                    its inputs, their defaults and what they mean
  calc.py money price=39.99 cpi=2.5     run it; anything left out uses the default
  calc.py idea --json '{"someonePays": 2}'
  add --format json for machine-readable output

Results made with a default input are only as good as that default: the output names every default it used.
"""
import json
import math
import sys
from decimal import ROUND_HALF_UP, Decimal

NA = "–"
INF = math.inf


class InputError(Exception):
    pass


# Number formats. Rounding is half up on the shortest decimal form, so figures match the web calculators.
def ok(n):
    return n is not None and not math.isnan(n) and not math.isinf(n)


def jsround(x):
    return math.floor(x + 0.5)


def group(n, low, high, grouping=True):
    q = Decimal(repr(float(n))).quantize(Decimal(1).scaleb(-high), rounding=ROUND_HALF_UP)
    s = f"{abs(q):,f}" if grouping else f"{abs(q):f}"
    if "." in s:
        head, tail = s.split(".")
        while len(tail) > low and tail.endswith("0"):
            tail = tail[:-1]
        s = head + ("." + tail if tail else "")
    return ("-" if q < 0 or (q == 0 and math.copysign(1, n) < 0) else "") + s


def money(n, dp=None):
    if not ok(n):
        return NA
    if dp is None:
        dp = 0 if abs(n) >= 10000 else 2
    return ("−" if n < 0 else "") + "$" + group(abs(n), dp, dp)


def pct(x, dp=None):
    if not ok(x):
        return NA
    if dp is None:
        dp = 1 if abs(x) < 0.1 and jsround(x * 1000) % 10 != 0 else 0
    scaled = Decimal(repr(float(x))) * 100
    q = scaled.quantize(Decimal(1).scaleb(-dp), rounding=ROUND_HALF_UP)
    return ("-" if q < 0 else "") + f"{abs(q):,f}%"


def num(n, dp=0):
    return NA if not ok(n) else group(n, dp, dp)


def num1(n):
    if not ok(n):
        return NA
    return num(n, 1 if abs(n) < 10 and jsround(n * 10) % 10 != 0 else 0)


def in_num(n):
    return group(n, 0, 4, grouping=n >= 10000)


def in_pct(n):
    return in_num(n) + "%"


def shown(text):
    if text in (NA, "∞"):
        return None if text == NA else text
    v = float(text.replace("$", "").replace(",", "").replace("%", "").replace("−", "-"))
    return int(v) if v == int(v) else v


# Input kinds
def n_in(desc, default=None, lo=0, hi=None, whole=False, choices=None, required=False):
    return {"kind": "number", "desc": desc, "default": default, "lo": lo, "hi": hi, "whole": whole, "choices": choices, "required": required}


def s_in(desc, default=None, choices=None):
    return {"kind": "text", "desc": desc, "default": default, "choices": choices, "required": False}


def p_in(desc, default):
    return n_in(desc + " (percent)", default, 0, 100)


PRICE = n_in("Price of the plan, charged once per billing period (USD).", 29.99)
PERIOD = s_in("How often the price is billed.", "year", ("week", "month", "year"))
FEE = n_in("Store fee in percent: 15 in Apple's Small Business Program and after a subscriber's first year; 30 otherwise.", 15, choices=(15, 30))
PER_YEAR = {"week": 52, "month": 12, "year": 1}


def read_inputs(cid, spec, raw):
    unknown = [k for k in raw if k not in spec]
    if unknown:
        raise InputError(f"Unknown input for {cid}: {', '.join(unknown)}. Allowed: {', '.join(spec)}.")
    out = {}
    for name, s in spec.items():
        v = raw.get(name)
        if v is None:
            if s["default"] is not None:
                out[name] = s["default"]
            elif s["required"]:
                raise InputError(f"{name} is required for {cid}: {s['desc']}")
            continue
        if s["kind"] == "number":
            if isinstance(v, str):
                try:
                    v = float(v.replace(",", "").replace("$", "").rstrip("%"))
                except ValueError:
                    raise InputError(f"{name} must be a number, got {v!r}.")
            if isinstance(v, bool) or not isinstance(v, (int, float)) or not ok(v):
                raise InputError(f"{name} must be a number, got {v!r}.")
            if s["whole"]:
                v = jsround(v)
            if s["lo"] is not None and v < s["lo"]:
                raise InputError(f"{name} must be at least {s['lo']}, got {v}.")
            if s["hi"] is not None and v > s["hi"]:
                raise InputError(f"{name} must be at most {s['hi']}, got {v}.")
            v = int(v) if v == int(v) else v
            if s["choices"] and v not in s["choices"]:
                raise InputError(f"{name} must be one of {', '.join(map(str, s['choices']))}, got {v}.")
        else:
            v = str(v)
            if s["choices"] and v not in s["choices"]:
                raise InputError(f"{name} must be one of {', '.join(s['choices'])}, got {v!r}.")
        out[name] = v
    return out


def div(a, b):
    return a / b if b else INF


# 1. Idea scorecard
IDEA_LINES = [
    ("someonePays", "Someone already pays for this", ("Nothing similar earns money", "Nearby apps earn, or people pay for non-app fixes", "An app in the niche makes $100K+/month or holds a top chart spot")),
    ("audienceSpends", "The audience already spends", ("Students, builders, people who'd make it themselves", "Mixed", "They buy gear, services or apps for this, or face a high-stakes moment")),
    ("evidence", "Evidence you collected", ("Only your hunch", "A handful of comments", "5+ different people, in their own words, in 2+ places")),
    ("reasonToComeBack", "A reason to come back tomorrow", ("One-and-done", "Weekly at best", "A natural daily or near-daily loop")),
    ("somethingLeftToSell", "Something left to sell", ("The entry feature is the whole value", "A small gap", "A clear next thing people will want and pay for")),
    ("billingMatchesUsage", "Billing matches usage", ("A subscription on a one-off need", "Not sure yet", "Recurring value for a subscription, or a one-time price for a one-time moment")),
    ("namedChannel", "One named channel", ("No plan beyond hoping it spreads", "A channel, but your buyers aren't really there", "Your buyers live there and many different creators cover the niche")),
    ("paidMath", "Paid math", ("First-year revenue per payer, after Apple's cut, is under about $30", "Close to it", "Clearly above it, or a free channel already works for you")),
    ("showsIn5Seconds", "Shows in 5 seconds", ("Needs explaining", "Clear with a caption", "An obvious before/after, or a moment that makes viewers ask which app it is")),
    ("shipInAWeek", "Ship in about a week", ("Months, licenses or hardware", "2 to 4 weeks", "Core loop and paywall in about a week")),
]


def idea(i):
    s = [i.get(k) for k, _, _ in IDEA_LINES]
    left = s.count(None)
    total = sum(x or 0 for x in s)
    parked = s[0] == 0 or s[6] == 0
    if parked:
        level, band = "bad", "Parked by a knockout: a 0 on line 1 or line 7 parks the idea, whatever the total."
    elif total >= 16:
        level, band = "good", "16–20: Run cheap tests this week."
    elif total >= 11:
        level, band = "warn", "11–15: Fix the weakest line or sharpen the angle, then re-score."
    else:
        level, band = "bad", "0–10: Park it."
    w = -1
    for n, x in enumerate(s):
        if x is not None and (w < 0 or x < s[w]):
            w = n
    weakest = f"{w + 1}. {IDEA_LINES[w][1]}" if w >= 0 else None
    # With lines unscored the total can still rise, so a total that isn't knocked out has no verdict yet.
    if left == 10:
        level, verdict = None, "Pick 0, 1 or 2"
    else:
        verdict = band + (f" Weakest line: {weakest}" if weakest else "")
        if left and not parked:
            verdict = f"Not final: {left} of 10 lines are unscored. So far: {verdict}"
    res = {"score": total, "maxScore": 20, "linesLeftToScore": left, "band": None if left == 10 else band, "weakestLine": weakest}
    for n, (_, label, lv) in enumerate(IDEA_LINES):
        res[f"line{n + 1}"] = f"{label}: " + (NA if s[n] is None else f"{s[n]} ({lv[s[n]]})")
    work = [f"Score = {' + '.join(NA if x is None else str(x) for x in s)} = {total} / 20" + (f" ({left} lines left to score)" if left else "")]
    if parked and left < 10:
        work.append(f"Knockout: line {1 if s[0] == 0 else 7} is 0.")
    return res, verdict, level, work


# 2. AI cost per subscriber
def aicost(i):
    cost, uses, days = i["costPerAiUse"], i["usesPerActiveDay"], i["activeDaysPerMonth"]
    ppy = PER_YEAR[i["billingPeriod"]]
    net = (i["price"] * (1 - i["storeFeePercent"] / 100) * ppy) / 12
    ai = cost * uses * days
    free = i["freeUsersPerSubscriber"] * i["freeUsesPerFreeUserPerMonth"] * cost
    share = (ai + free) / net if net > 0 else INF
    margin = net - ai - free
    cap = (net - free) / (cost * days) if cost * days > 0 else INF
    level = "bad" if margin < 0 else "warn" if share > 0.5 else "good"
    cap_s = num1(max(cap, 0)) if ok(cap) else "∞"
    verdict = ("Each subscriber costs more in AI than they pay you. Cap usage, use a smaller model, cache answers, or charge more." if margin < 0 else
               f"AI eats {pct(share)} of what each subscriber pays you, before acquisition costs. Set a per-user daily cap well below {cap_s if ok(cap) else NA} uses, plus a spending cap with your provider.")
    return ({"aiCostPerSubscriberMonthly": shown(money(ai)), "freeUsersAiCostPerSubscriberMonthly": shown(money(free)),
             "netRevenuePerSubscriberMonthly": shown(money(net)), "aiShareOfNetPercent": shown(pct(share)),
             "leftPerSubscriberMonthly": shown(money(margin)), "usesPerDayThatEatAllOfIt": shown(cap_s)},
            verdict, level,
            [f"AI cost per subscriber a month = {money(cost)} × {in_num(uses)} uses × {in_num(days)} days = {money(ai)}",
             f"Free users' AI cost, per subscriber = {money(free)}",
             f"Net revenue per subscriber a month = {money(i['price'])} × (1 − {in_pct(i['storeFeePercent'])}) × {ppy} a year ÷ 12 = {money(net)}",
             f"Left per subscriber a month = {money(net)} − {money(ai)} − {money(free)} = {money(margin)}"])


# 3. Paywall price lines
def price(i):
    w, a = i["weeklyPrice"], i["annualPrice"]
    wy = w * 52
    save = 1 - a / wy if wy > 0 else math.nan
    l1 = f"{money(a)} a year (about {money(a / 52)} a week)"
    l2 = f"{money(w)} a week"
    return ({"annualPerWeek": shown(money(a / 52)), "annualPerMonth": shown(money(a / 12)), "weeklyOverAYear": shown(money(wy)),
             "annualSavesVsWeeklyPercent": shown(pct(save)), "paywallLineAnnual": l1, "paywallLineWeekly": l2},
            f"Paywall lines:\n{l1}\n{l2}", None,
            [f"Annual, per week = {money(a)} ÷ 52 = {money(a / 52)}", f"Weekly, over a year = {money(w)} × 52 = {money(wy)}",
             f"Annual saves vs weekly = {pct(save)}"])


# 4. The 3 ratios
FIX = ("Weakest link: the message. Views aren't turning into installs, so the content isn't showing the value, or not enough people want this.",
       "Weakest link: onboarding. People leave before they see the offer. Fix onboarding before you touch the price.",
       "Weakest link: the offer. The idea works; the product, plans, price or paywall don't yet.")


def ratios(i):
    v, n, pw, paid = i["views"], i["installs"], i["reachedPaywall"], i["paid"]
    r1 = n / v * 1000 if v > 0 else math.nan
    r2 = pw / n if n > 0 else math.nan
    r3 = paid / pw if pw > 0 else math.nan
    allr = paid / n if n > 0 else math.nan
    st = [(r1 >= 5, r1), (r2 >= 0.75, r2), (r3 >= 0.1, r3)]
    fail = next((k for k, (good, r) in enumerate(st) if ok(r) and not good), -1)
    lab = lambda k: None if not ok(st[k][1]) else "On target" if st[k][0] else "Below target"
    return ({"installsPer1000Views": shown(num1(r1)), "installsPer1000ViewsStatus": lab(0), "installsReachingPaywallPercent": shown(pct(r2)),
             "installsReachingPaywallStatus": lab(1), "paywallViewersWhoPayPercent": shown(pct(r3)), "paywallViewersWhoPayStatus": lab(2),
             "installsThatPayPercent": shown(pct(allr)), "weakestLink": None if fail < 0 else ("message", "onboarding", "offer")[fail]},
            "All 3 ratios are on target. Check day-7 and day-30 retention before you scale spend." if fail < 0 else FIX[fail],
            "good" if fail < 0 else "bad",
            [f"Installs per 1,000 views = {num1(r1)} (target 5)", f"Installs that reach the paywall = {pct(r2)} (target 75%+)",
             f"Paywall viewers who pay = {pct(r3)} (target 10%+)", f"Installs that pay = {pct(allr)}"])


# 5. LTV, CAC and payback
def money_calc(i):
    keep = (1 - i["storeFeePercent"] / 100) * (1 - i["refundsPercent"] / 100) * (1 - i["otherCutsPercent"] / 100)
    net = i["price"] * keep - i["costPerPayerPerPeriod"]
    r = min(max(i["renewalRatePercent"] / 100, 0), 0.995)
    per, hz = i["billingPeriod"], i["horizon"]
    ppy = PER_YEAR[per]
    n = INF if hz == "all" else int(hz) * ppy
    charges = 1 / (1 - r) if n == INF else (1 - r ** n) / (1 - r)
    ltv = net * charges
    i2p, cpi = i["installsThatPayPercent"], i["cpi"]
    cac = cpi / (i2p / 100) if i2p > 0 else INF
    ratio = ltv / cac if 0 < cac < INF else INF if cac == 0 else 0
    k = None
    if net > 0 and cac < INF:
        cum, w = 0.0, 1.0
        for c in range(1, int(ppy * 10 if n == INF else n) + 1):
            cum += net * w
            w *= r
            if cum >= cac - 1e-9:
                k = c
                break
    label = {"1": "1 year", "2": "2 years", "all": "No limit"}[hz]
    if net <= 0:
        level, verdict = "loss", "You lose money on every charge, before you spend anything on ads. Raise the price or cut the costs per payer."
    elif ratio < 1:
        level, verdict = "bad", "Each payer costs more than they bring in. Cut CPI, raise the share of installs that pay, or charge more."
    elif ratio < 1.3:
        level, verdict = "thin", "Thin. It breaks even on paper, but the cash comes back slowly."
    else:
        level = "good"
        verdict = f"Works on paper: each $1 you spend comes back as {money(ratio)} within {label if hz != 'all' else 'a payer' + chr(39) + 's lifetime'}. The bar founders build on is about $1.30."
    dur = lambda x: f"{num(x)} {per}" + ("" if x == 1 else "s")
    pay = "On the first charge" if k == 1 else f"At charge {num(k)}, {dur(k - 1)} after the first" if k else f"Not within {'10 years' if hz == 'all' else label}"
    be = i["price"] / net if net > 0 else INF
    d0 = i2p / 100 * i["price"] / cpi if cpi > 0 else INF
    two = lambda x: shown(num(x, 2))
    return ({"netPerCharge": shown(money(net)), "chargesPerPayer": two(charges), "ltv": shown(money(ltv)), "cac": shown(money(cac)),
             "ltvToCac": two(ratio) if ok(ratio) else "∞", "horizon": label, "paybackCharge": k, "payback": pay, "breakEvenRoas": two(be),
             "day0Roas": two(d0), "breakEvenCpi": shown(money(i2p / 100 * net)), "netPer1000Views": shown(money(i["installsPer1000Views"] * i2p / 100 * net))},
            verdict, level,
            [f"Net per charge = {money(i['price'])} × (1 − {in_pct(i['storeFeePercent'])}) × (1 − {in_pct(i['refundsPercent'])}) × (1 − {in_pct(i['otherCutsPercent'])}) − {money(i['costPerPayerPerPeriod'])} = {money(net)}",
             f"LTV = {money(net)} × {num(charges, 2)} charges = {money(ltv)}",
             f"CAC = {money(cpi)} ÷ {in_pct(i2p)} = {money(cac)}",
             f"Payback: {pay}. Add up to about 2.5 months for the App Store payout."])


# 6. Apple asset checker
SPECS = [("productPageHeader", "Product page header", (21, 9), (3840, 1646), None, None, ("png",), True),
         ("searchResults", "Search results", (3, 2), None, (1920, 1280), (3840, 2560), ("jpeg", "png"), True),
         ("universalAsset", "Universal asset", (16, 9), (5244, 2950), None, None, ("png",), False),
         ("inAppEventCard", "In-app event card", (16, 9), None, (1920, 1080), (3840, 2160), ("jpeg", "png"), True),
         ("inAppEventDetails", "In-app event details", (9, 16), None, (1080, 1920), (2160, 3840), ("jpeg", "png"), True)]


def assets(i):
    w, h, video = i["width"], i["height"], i["kind"] == "video"
    g = math.gcd(w, h)
    yours = f"{w // g}:{h // g}" if w // g <= 64 and h // g <= 64 else group(w / h, 2, 2, grouping=False) + ":1"
    res, fits, nofit = {}, [], []
    for key, name, rt, exact, lo, hi, types, can_video in SPECS:
        why = []
        if exact:
            if (w, h) != exact:
                why.append(f"needs exactly {exact[0]} × {exact[1]}")
        else:
            want = rt[0] / rt[1]
            if abs(w / h - want) / want > 0.004:
                why.append(f"needs {rt[0]}:{rt[1]}; yours is {yours}")
            elif w < lo[0] or h < lo[1]:
                why.append(f"too small: at least {lo[0]} × {lo[1]}")
            elif w > hi[0] or h > hi[1]:
                why.append(f"too large: at most {hi[0]} × {hi[1]}")
        if video:
            d = i.get("durationSeconds")
            if not can_video:
                why.append("image only")
            elif d is not None and not 5 <= d <= 30:
                why.append("videos must be 5–30 seconds")
        else:
            if i.get("fileType") and i["fileType"] not in types:
                why.append("needs " + " / ".join(t.upper() for t in types))
            if i.get("hasTransparency") == "yes":
                why.append("has transparent areas")
        size = f"{exact[0]} × {exact[1]}" if exact else f"{lo[0]} × {lo[1]} – {hi[0]} × {hi[1]}"
        res[key] = "Doesn't fit: " + "; ".join(why) if why else f"Fits · {rt[0]}:{rt[1]} · {size}"
        (nofit if why else fits).append(name)
    verdict = " ".join(x for x in (f"Fits: {', '.join(fits)}." if fits else "", f"Doesn't fit: {', '.join(nofit)}." if nofit else "") if x)
    return res, verdict, None, [f"Your {i['kind']}: {w} × {h} ({yours})", "Apple updates these sizes: check its creative assets page before you export."]


# 7. Video checkup
CHANGE = {0: "Add downloads to check the path from the video to the App Store.",
          1: "The account. Keep warming it, post plain niche videos, and give it 2 to 3 weeks.",
          2: "The hook. Try a new first frame and first line.",
          3: "Viewers leave after second 3. Tighten the middle and reach the payoff sooner.",
          4: "The demo or the ask. Keep the format; sharpen the demo and the call to action.",
          5: "The path after the video. Keep the hook; make the use case clearer, name the app, ask earlier, and check the store page.",
          6: "Nothing's broken. Remake it with one change at a time and spread it across accounts."}


def post(i):
    tt = i["platform"] == "tiktok"
    v, hold, dl = i["views"], i["stillWatchingAfterSecond1Percent"], i.get("downloads")
    hook_t, eng_t = (60, 0.05) if tt else (50, 0.03)
    eng = i["engagements"] / v if v > 0 else math.nan
    dpk = dl / v * 1000 if dl is not None and v > 0 else math.nan
    good = ok(dpk) and dpk >= 5
    d = 1 if v < 10 else 2 if v < 1000 else (6 if good else 3) if v < 10000 else 0 if dl is None else 6 if good else 5 if v >= 100000 else 4
    st = lambda b: "On target" if b else "Below target"
    return ({"hookPercent": shown(pct(hold / 100)), "hookTargetPercent": hook_t, "hookStatus": st(hold >= hook_t),
             "engagementPercent": shown(pct(eng, 1)), "engagementTargetPercent": 5 if tt else 3, "engagementStatus": st(eng >= eng_t) if ok(eng) else None,
             "downloadsPer1000Views": shown(num1(dpk)), "downloadsPer1000ViewsTarget": 5, "downloadsPer1000ViewsStatus": st(good) if ok(dpk) else None},
            "What to change: " + CHANGE[d], "good" if d == 6 else None if d == 0 else "warn",
            [f"Hook = {pct(hold / 100)} (target {hook_t}%+)", f"Engagement = {pct(eng, 1)} (target {5 if tt else 3}%+)",
             f"Downloads per 1,000 views = {num1(dpk)} (target 5)"])


# 8. Creator deal check
def creator(i):
    per_dl = i["netRevenuePerPayer"] * i["downloadsThatPayPercent"] / 100
    be = per_dl * i["downloadsPer1000Views"]
    views = i["postsInDeal"] * i["expectedViewsPerPost"]
    cpm = i["dealPrice"] / (views / 1000) if views > 0 else INF
    payers = views / 1000 * i["downloadsPer1000Views"] * i["downloadsThatPayPercent"] / 100
    per = i["dealPrice"] / payers if payers > 0 else INF
    top = be * i["expectedViewsPerPost"] / 1000
    good = cpm <= be
    return ({"breakEvenCpm": shown(money(be)), "dealCpm": shown(money(cpm)), "mostPerDownload": shown(money(per_dl)),
             "expectedPayingUsers": shown(num(payers)), "costPerPayingUser": shown(money(per)), "mostPerVideo": shown(money(top))},
            "Inside the line: at these rates the deal pays back. Count results per creator to check the rates hold." if good else
            f"Above break-even: each payer would cost more than they're worth. Offer up to {money(top)} per video, or a pay-for-performance deal.",
            "good" if good else "bad",
            [f"Most you can pay per download = {money(per_dl)}", f"Break-even CPM = {money(be)}", f"This deal's CPM = {money(cpm)}",
             f"Most you can pay per video = {money(top)}"])


# 9. First ad test planner
def adtest(i):
    first, budget, cpa, daily = i["averageFirstPayment"], i["testBudget"], i["targetCpa"], i["dailyBudgetPerAdSet"]
    be = i["installsThatPayPercent"] / 100 * first
    net = be * (1 - i["storeFeePercent"] / 100)
    days = budget / (i["adSets"] * daily) if daily > 0 else INF
    rev = 0.7 * budget
    need = math.ceil(rev / first) if first > 0 else INF
    warn = []
    if daily < 2 * cpa:
        warn.append("Your daily budget per ad set is under 2× your target CPA, so each ad set can't win a couple of conversions a day.")
    if days > 31:
        warn.append("At this pace the test runs longer than a month. Plan the decision for about 1 month in.")
    dp = 0 if cpa >= 100 else 2
    return ({"breakEvenCpi": shown(money(net)), "breakEvenCpiBeforeStoreFee": shown(money(be)), "dailyBudgetPerAdSetLow": shown(money(2 * cpa, dp)),
             "dailyBudgetPerAdSetHigh": shown(money(3 * cpa, dp)), "testLengthDays": shown(num1(days)), "judgeEachAdAfterSpendLow": shown(money(2 * cpa)),
             "judgeEachAdAfterSpendHigh": shown(money(3 * cpa)), "revenueToKeepGoing": shown(money(rev)), "payingUsersNeeded": shown(num(need))},
            " ".join(warn) or "Write the rule down before launch: early ROAS above 0.70, keep going and improve the funnel. Below it after a month, stop: fix conversion or move to the next app.",
            "warn" if warn else "good",
            [f"Break-even CPI = {money(net)} after the store fee", f"Test length = {num1(days)} days",
             f"Judge each ad after {money(2 * cpa)}–{money(3 * cpa)} of spend", f"Revenue to keep going = 0.70 × {money(budget)} = {money(rev)}"])


# 10. Kill, keep or scale an ad
def adjudge(i):
    base, spend, conv = i["normalCpa"], i["adSpend"], i["conversions"]
    m = i["clearlyMarginPercent"] / 100
    lo, hi = 2 * base, 3 * base
    cpa = spend / conv if conv > 0 else INF
    rng = f"{money(lo)}–{money(hi)}"
    if spend < lo:
        level = "warn"
        v = f"Early read: {money(cpa)} CPA so far. Judge it once it has spent {rng}." if conv > 0 else f"Not enough spend yet. Let it run to about {rng} before you judge it."
    elif conv == 0:
        level, v = "bad", "Kill it: real spend and no conversions. Park it in the zombie campaign instead of deleting it."
    elif cpa >= base * (1 + m):
        level, v = "bad", "Kill it: the CPA is clearly worse than your normal. Park it in the zombie campaign."
    elif cpa <= base * (1 - m):
        level, v = "good", "Winner: make variations and duplicate it into your scaling campaign."
    else:
        level = "warn"
        v = "Close to your normal CPA. " + ("The CTR or hook rate is strong: keep testing and try a new hook." if i["ctrVsNormal"] == "strong" else
                                            "Keep testing. If the CTR or hook rate is weak, a new hook is the first thing to try.")
    b = i["winningDailyBudget"]
    to = jsround(b * 1.2 * 100) / 100
    return ({"cpa": shown(money(cpa)), "realSpendLow": shown(money(lo)), "realSpendHigh": shown(money(hi)), "scaleFromDaily": shown(money(b)), "scaleToDaily": shown(money(to))},
            v, level, [f"Real spend = 2–3× {money(base)} = {rng}", f"This ad's CPA = {money(cpa)}",
                       f"Scaling a steady winner: {money(b)} → {money(to)} a day (+20%), then wait 48 hours"])


CALCS = {
    "idea": ("Idea scorecard: score an idea out of 20", {"name": s_in("The idea, in a few words."),
             **{k: n_in(f"Line {n + 1}, {label}: 0 = {lv[0]}; 1 = {lv[1]}; 2 = {lv[2]}", None, choices=(0, 1, 2)) for n, (k, label, lv) in enumerate(IDEA_LINES)}}, idea,
             "A 0 on line 1 or line 7 parks the idea whatever the total."),
    "aicost": ("What an AI feature costs per subscriber", {"costPerAiUse": n_in("Cost per AI use (USD).", 0.01), "usesPerActiveDay": n_in("AI uses per active day, per subscriber.", 5),
               "activeDaysPerMonth": n_in("Active days per month.", 20, 0, 31, True), "freeUsesPerFreeUserPerMonth": n_in("Free AI uses per free user a month.", 3),
               "freeUsersPerSubscriber": n_in("Free users per subscriber.", 9), "price": PRICE, "billingPeriod": PERIOD, "storeFeePercent": FEE}, aicost,
               "Margin per subscriber = net price − their AI cost − your share of free users' AI cost − acquisition cost."),
    "price": ("Honest paywall price lines for a weekly and a yearly plan", {"weeklyPrice": n_in("Price of the weekly plan (USD).", 4.99), "annualPrice": n_in("Price of the annual plan (USD).", 29.99)}, price,
              "Make the amount actually billed, and how often, the clearest price on the screen. Put the per-week figure beside it in smaller type."),
    "ratios": ("Find the weak link in the funnel", {"views": n_in("Views of your content.", 20000, whole=True), "installs": n_in("Installs.", 100, whole=True),
               "reachedPaywall": n_in("Installs that reached the paywall.", 75, whole=True), "paid": n_in("Installs that paid.", 8, whole=True)}, ratios,
               "Targets: about 5 installs per 1,000 views, 75%+ of installs reaching the paywall, 10%+ of paywall viewers paying. Fix the first one that is below."),
    "money": ("What a customer is worth, costs, and when the money comes back", {"price": PRICE, "billingPeriod": PERIOD, "storeFeePercent": FEE, "refundsPercent": p_in("Refunds", 5),
              "otherCutsPercent": p_in("Other cuts: tax inside the price, affiliate codes, payout fees", 0), "costPerPayerPerPeriod": n_in("Cost to serve a payer per billing period (USD).", 0),
              "renewalRatePercent": p_in("Payers who renew each billing period", 30), "horizon": s_in("Count renewals for 1 year, 2 years or all.", "2", ("1", "2", "all")),
              "cpi": n_in("Cost per install of PAID traffic: ad spend divided by installs from ads (USD). Not divided by all installs.", 2), "installsThatPayPercent": p_in("Installs that pay", 7.5), "installsPer1000Views": n_in("Installs per 1,000 views.", 5)}, money_calc,
              "The bar founders build on: $1 of spend that eventually brings back about $1.30."),
    "assets": ("Check an image or video against Apple's creative slots", {"width": n_in("Width in pixels.", None, 1, None, True, required=True), "height": n_in("Height in pixels.", None, 1, None, True, required=True),
               "kind": s_in("image or video.", "image", ("image", "video")), "durationSeconds": n_in("Video length in seconds, if known."),
               "fileType": s_in("png, jpeg or other, if known.", None, ("png", "jpeg", "other")), "hasTransparency": s_in("yes or no, if known.", None, ("yes", "no"))}, assets,
               "No transparency; videos 5–30 seconds at 30 or 60 frames per second."),
    "post": ("What to change after one video", {"platform": s_in("Where it was posted.", "tiktok", ("tiktok", "reels")), "views": n_in("Views.", 2400, whole=True),
             "stillWatchingAfterSecond1Percent": p_in("Viewers still watching after second 1", 52), "engagements": n_in("Likes + comments + shares + saves.", 96, whole=True),
             "downloads": n_in("Downloads from the post. Leave out if unknown.", None, whole=True)}, post, "Judge on downloads, not views."),
    "creator": ("The most you can pay a creator, and whether a deal fits", {"netRevenuePerPayer": n_in("Net revenue per payer in your payback window (USD).", 20), "downloadsThatPayPercent": p_in("Downloads that pay", 10),
                "downloadsPer1000Views": n_in("Downloads per 1,000 views.", 5), "dealPrice": n_in("Price of the deal (USD).", 1000), "postsInDeal": n_in("Posts in the deal.", 4, whole=True),
                "expectedViewsPerPost": n_in("Expected views per post.", 50000, whole=True)}, creator, "Work out the ceiling before you discuss rates, and write it down. The ceiling only breaks even: aim below it."),
    "adtest": ("Plan the first ad test", {"installsThatPayPercent": p_in("Installs that pay", 10), "averageFirstPayment": n_in("Average first payment (USD).", 20), "storeFeePercent": FEE,
               "testBudget": n_in("Total test budget (USD).", 500), "adSets": n_in("Number of ad sets.", 2, 1, None, True), "dailyBudgetPerAdSet": n_in("Daily budget per ad set (USD).", 30),
               "targetCpa": n_in("Target CPA: what you'll pay per trial or purchase (USD).", 15)}, adtest, "Early ROAS above 0.70: keep going. Below it after a month: stop."),
    "adjudge": ("Kill, keep or scale one ad", {"normalCpa": n_in("Your normal CPA (USD). None yet? Use the most a customer may cost: ltv from calc.py money.", 20), "adSpend": n_in("This ad's spend so far (USD).", 45), "conversions": n_in("This ad's conversions.", 1, whole=True),
                "clearlyMarginPercent": p_in("What clearly better or worse means, away from your normal CPA", 20), "ctrVsNormal": s_in("CTR or hook rate against your normal.", "normal", ("strong", "normal", "weak")),
                "winningDailyBudget": n_in("A winning ad set's daily budget now (USD).", 50)}, adjudge, "Judge after real spend, 2–3 times your normal CPA, never after a number of days. No separate campaign for parked ads? Just turn it off."),
}


# A verdict resting on one of these is about the default, not about the user's app.
CRITICAL = {
    "aicost": ("costPerAiUse", "usesPerActiveDay", "price"), "price": ("weeklyPrice", "annualPrice"), "ratios": ("views", "installs", "reachedPaywall", "paid"),
    "money": ("price", "cpi", "installsThatPayPercent", "renewalRatePercent"), "post": ("views", "stillWatchingAfterSecond1Percent", "engagements"),
    "creator": ("netRevenuePerPayer", "downloadsThatPayPercent", "downloadsPer1000Views", "dealPrice", "postsInDeal", "expectedViewsPerPost"),
    "adtest": ("installsThatPayPercent", "averageFirstPayment", "targetCpa"), "adjudge": ("normalCpa", "adSpend", "conversions"),
}


def run(cid, raw):
    if cid not in CALCS:
        raise InputError(f"No calculator called {cid}. Try: {', '.join(CALCS)}.")
    _, spec, fn, rule = CALCS[cid]
    given = {k: v for k, v in raw.items() if v is not None}
    inputs = read_inputs(cid, spec, given)
    results, verdict, level, working = fn(inputs)
    defaults = [k for k in inputs if k not in given]
    guessed = [k for k in CRITICAL.get(cid, ()) if k in defaults]
    caution = f"The verdict rests on {', '.join(f'{k} = {inputs[k]}' for k in guessed)}, which wasn't given. It's an example, not an answer about this app." if guessed else None
    if cid == "money" and inputs["billingPeriod"] != "year" and "renewalRatePercent" in defaults:
        caution += " The 30% renewal default is for yearly plans; weekly and monthly plans renew far more often."
    return {"calculator": cid, "caution": caution, "inputs": inputs, "defaultsUsed": defaults, "results": results, "verdict": verdict, "level": level, "working": working, "rule": rule}


def words(key):
    return "".join(" " + c.lower() if c.isupper() else c for c in key).strip()


def main(argv):
    fmt = "text"
    if "--format" in argv:
        at = argv.index("--format")
        fmt = argv[at + 1] if at + 1 < len(argv) else "text"
        del argv[at:at + 2]
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__.strip())
        return 0
    if argv[0] == "list":
        for cid, (title, *_ ) in CALCS.items():
            print(f"{cid:8} {title}")
        return 0
    if len(argv) > 1 and argv[1] in ("-h", "--help"):
        argv = ["help", argv[0]]
    if argv[0] == "help":
        if len(argv) < 2 or argv[1] not in CALCS:
            raise InputError(f"Which one? {', '.join(CALCS)}")
        title, spec, _, rule = CALCS[argv[1]]
        print(f"{argv[1]}: {title}\n")
        for k, s in spec.items():
            d = "required" if s["required"] else f"default {s['default']}" if s["default"] is not None else "optional"
            print(f"  {k} ({d}{'; ' + ' / '.join(map(str, s['choices'])) if s['choices'] else ''})\n      {s['desc']}")
        print(f"\nRule: {rule}")
        return 0
    raw = {}
    rest = argv[1:]
    while rest:
        a = rest.pop(0)
        if a == "--json":
            if not rest:
                raise InputError("--json needs a value.")
            try:
                got = json.loads(rest.pop(0))
            except ValueError as e:
                raise InputError(f"--json isn't valid JSON: {e}")
            if not isinstance(got, dict):
                raise InputError("--json must be an object of named values.")
            raw.update(got)
        elif "=" in a:
            k, v = a.split("=", 1)
            raw[k.lstrip("-")] = v
        else:
            raise InputError(f"Write inputs as name=value, got {a!r}. See: calc.py help {argv[0]}")
    out = run(argv[0], raw)
    if fmt == "json":
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return 0
    if argv[0] == "adjudge" and out["level"] != "good":
        for k in ("scaleFromDaily", "scaleToDaily"):
            out["results"].pop(k)
        out["working"].pop()
    print(f"{CALCS[argv[0]][0]}\n")
    if out["caution"]:
        print(f"CAREFUL: {out['caution']}\n")
    print(f"{out['verdict']}\n")
    for k, v in out["results"].items():
        print(f"  {words(k)}: {NA if v is None else v}")
    print("\nWorking")
    for w in out["working"]:
        print(f"  {w}")
    print(f"\nRule: {out['rule']}")
    if out["defaultsUsed"]:
        print("\nDefaults used, not the user's numbers: " + ", ".join(f"{k}={out['inputs'][k]}" for k in out["defaultsUsed"]))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except InputError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(2)
