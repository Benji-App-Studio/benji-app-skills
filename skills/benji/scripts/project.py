#!/usr/bin/env python3
"""Keeps one app's plan and progress in its folder, so any later chat can pick up where the last one stopped.

  project.py init --name "Tiny Wins" [--idea "..."] [--track template|custom] [--start-at STEP]
  project.py status                      progress and the next step
  project.py step [STEP]                 one step in full (the next open one when left out)
  project.py save STEP --data '{"key": ...}' | --file work.json [--done]
  project.py track template|custom       which path the app is on
  project.py skip STEP --why "..."       leave a step out on purpose
  project.py note "..."                  add a dated note
  project.py history STEP                earlier rounds of a step that repeats, such as the weekly review
  project.py rename "New name"
  project.py steps                       every step with its state

Run it from the app's folder (with this script's full path), or add --dir PATH. It writes benji/project.json (the record) and benji/PLAN.md
(the same, readable). Python 3.9+, nothing to install.
"""
import argparse
import json
import os
import re
import sys
from datetime import date
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
SKILLS_ROOT = SKILL.parent
DATA = json.loads((SKILL / "data/steps.json").read_text(encoding="utf-8"))
STEPS = {s["id"]: s for s in DATA["steps"]}
STAGES = {s["stage"]: s for s in DATA["stages"]}
SECRET = re.compile(r"-----BEGIN|\bAIza[0-9A-Za-z_-]{30,}|\bxai-[A-Za-z0-9]{16,}|\bxox[abprs]-|\bsk_[A-Za-z0-9]{8,}|\bbao_[A-Za-z0-9]{8,}|\bsk-[A-Za-z0-9_-]{16,}|\bgh[pousr]_[A-Za-z0-9]{20,}|\bAKIA[0-9A-Z]{16}\b|\beyJ[A-Za-z0-9_-]{20,}\.")


def fail(msg):
    print(f"Error: {msg}", file=sys.stderr)
    sys.exit(2)


def find(start):
    """The nearest benji/project.json, here or in a folder above."""
    here = Path(start).resolve()
    for folder in (here, *here.parents):
        if (folder / "benji/project.json").is_file():
            return folder
    return None


def load(args):
    folder = find(args.dir)
    if not folder:
        fail("no project here yet. Start one with: project.py init --name \"App name\"")
    try:
        return folder, json.loads((folder / "benji/project.json").read_text(encoding="utf-8"))
    except ValueError as e:
        fail(f"{folder}/benji/project.json isn't valid JSON ({e}). Fix or restore it; nothing was changed.")


def on_track(p):
    """The steps this project goes through. Until a track is picked, both starting paths stay out of the way."""
    track = p.get("track")
    return [s for s in DATA["steps"] if (track in s["tracks"]) or (track is None and len(s["tracks"]) > 1)]


def state(p, sid):
    return p["steps"].get(sid, {}).get("status", "open")


def next_step(p):
    return next((s for s in on_track(p) if state(p, s["id"]) not in ("done", "skipped")), None)


def decision(p):
    return str(p["steps"].get("s1-decide", {}).get("data", {}).get("decision", "")).strip().lower()


def what_next(p):
    if decision(p) == "drop":
        return "This idea was dropped. Start the next one in a new folder with project.py init, or go back with: project.py step s1-find-problems"
    n = next_step(p)
    if not n:
        return "Every step is done. Repeat s5-weekly-review each week."
    if n["id"] == "s1-decide" and decision(p) == "test":
        return "Next: run the test written down in s1-decide. Then save its result there with decision go or drop."
    return f"Next: {n['id']}, {n['title']} (skill: {n['skill']})"


def readable(value, depth=0):
    pad = "  " * depth
    if isinstance(value, dict):
        out = []
        for k, v in value.items():
            if isinstance(v, (dict, list)) and v:
                out.append(f"{pad}- **{k}:**\n{readable(v, depth + 1)}")
            else:
                out.append(f"{pad}- **{k}:** {readable(v)}")
        return "\n".join(out)
    if isinstance(value, list):
        rows = []
        for v in value:
            if isinstance(v, dict):
                flat = "; ".join(f"{k}: {'yes' if x is True else 'no' if x is False else x}" for k, x in v.items() if not isinstance(x, (dict, list)))
                rows.append(f"{pad}- {flat or 'item'}")
                rows += [f"{pad}  - **{k}:**\n{readable(x, depth + 2)}" for k, x in v.items() if isinstance(x, (dict, list)) and x]
            elif isinstance(v, list):
                rows.append(readable(v, depth + 1))
            else:
                rows.append(f"{pad}- {v}")
        return "\n".join(rows)
    text = "yes" if value is True else "no" if value is False else str(value)
    return text if "\n" not in text or depth else "\n\n" + text + "\n"


def write(folder, p):
    out = folder / "benji"
    out.mkdir(parents=True, exist_ok=True)
    p["updated"] = date.today().isoformat()
    tmp = out / "project.json.tmp"
    tmp.write_text(json.dumps(p, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    os.replace(tmp, out / "project.json")
    lines = [f"# {p['name']}", "", p.get("idea") or "", "",
             "Written by project.py from project.json. Change it with the script, not by hand.", ""]
    steps = on_track(p)
    for n, stage in STAGES.items():
        mine = [s for s in steps if s["stage"] == n]
        if not mine:
            continue
        lines += [f"## {n}. {stage['title']}", ""]
        for s in mine:
            st = state(p, s["id"])
            mark = {"done": "x", "skipped": "-"}.get(st, " ")
            rec = p["steps"].get(s["id"], {})
            lines.append(f"- [{mark}] {s['title']}" + (f" (skipped: {rec['why']})" if st == "skipped" else " (started)" if st == "started" else ""))
        lines.append("")
    for s in steps:
        data = p["steps"].get(s["id"], {}).get("data")
        if data:
            lines += [f"## {s['title']}", "", readable(data), ""]
            past = p["steps"][s["id"]].get("history", [])
            if past:
                lines += [f"Earlier rounds: {', '.join(h['date'] for h in past)} (project.py history {s['id']})", ""]
    if p.get("notes"):
        lines += ["## Notes", ""] + [f"- {n['date']}: {n['text']}" for n in p["notes"]] + [""]
    (out / "PLAN.md").write_text(re.sub(r"\n{3,}", "\n\n", "\n".join(lines)), encoding="utf-8")


def step_or_fail(sid):
    if sid not in STEPS:
        fail(f"no step called {sid}. Steps: {', '.join(STEPS)}")
    return STEPS[sid]


def show_step(s, p=None):
    print(f"{s['id']}  (stage {s['stage']}: {STAGES[s['stage']]['title']})\n{s['title']}\n\nGoal: {s['goal']}")
    print(f"Skill: {s['skill']}")
    for title, key in (("Ask", "ask"), ("Do", "instructions")):
        if s.get(key):
            print(f"\n{title}:")
            for x in s[key]:
                print(f"  - {x}")
    if s["read"]:
        print("\nRead what the step needs:")
        for r in s["read"]:
            f = SKILLS_ROOT / r
            print(f"  - {f}" + ("" if f.exists() else "   (missing: install the whole package, not one skill)"))
    if s.get("calculators"):
        print("\nCalculators: " + ", ".join(f"{SKILL}/scripts/calc.py {c}" for c in s["calculators"]))
    print("\nSave:")
    for o in s["output"]:
        print(f"  - {o['key']}{'' if o['required'] else ' (optional)'}: {o['description']}")
    print("\nDone when:")
    for x in s["doneWhen"]:
        print(f"  - {x}")
    if p and p["steps"].get(s["id"], {}).get("data"):
        print("\nSaved so far:\n" + json.dumps(p["steps"][s["id"]]["data"], ensure_ascii=False, indent=2))


def cmd_init(a):
    folder = Path(a.dir).resolve()
    if not folder.is_dir():
        fail(f"{folder} isn't a folder. Make it first.")
    if any((d / x).exists() for d in (folder, *folder.parents) for x in ("SKILL.md", "GUIDE.md", ".benji-skills")):
        fail("this is inside the skills folder, which is replaced on every update. Run it from the app's own folder, or add --dir PATH.")
    if (folder / "benji/project.json").exists():
        fail(f"{folder} already has a project. See it with: project.py status")
    if not a.name.strip():
        fail("the project needs a name (a working title is fine).")
    p = {"version": 1, "name": a.name.strip(), "idea": a.idea or "", "track": a.track, "created": date.today().isoformat(), "steps": {}, "notes": []}
    if a.start_at:
        step_or_fail(a.start_at)
        for s in DATA["steps"]:
            if s["id"] == a.start_at:
                break
            p["steps"][s["id"]] = {"status": "skipped", "why": "already past this when the project was set up"}
    write(folder, p)
    print(f"Started {p['name']} in {folder}/benji")
    if a.start_at:
        gaps = [g for g in ("s1-decide", "s3-analytics", "s4-unit-economics", "s4-price", "s4-store-products", "s4-paywall") if state(p, g) == "skipped"]
        if gaps:
            print("Taken as done already. Ask the user, and do any that aren't: " + "; ".join(f"{g} ({STEPS[g]['title']})" for g in gaps))
    print(what_next(p))


def cmd_status(a):
    folder, p = load(a)
    steps = on_track(p)
    done = sum(state(p, s["id"]) == "done" for s in steps)
    skipped = sum(state(p, s["id"]) == "skipped" for s in steps)
    print(f"{p['name']}  ({folder})")
    print(f"Track: {p.get('track') or 'not picked yet'}")
    print(f"{done} of {len(steps)} steps done" + (f", {skipped} skipped" if skipped else ""))
    print(what_next(p))
    for x in p.get("notes", [])[-3:]:
        print(f"Note {x['date']}: {x['text']}")


def cmd_step(a):
    found = find(a.dir)
    p = load(a)[1] if found else None
    if a.step:
        return show_step(step_or_fail(a.step), p)
    if not p:
        fail("no project here yet, so say which step: project.py step s1-find-problems")
    n = next_step(p)
    if n and decision(p) != "drop":
        show_step(n, p)
    else:
        print(what_next(p))


def cmd_save(a):
    folder, p = load(a)
    s = step_or_fail(a.step)
    if (a.data is None) == (a.file is None) and not (a.done and a.data is None and a.file is None):
        fail("give the work with --data '{...}' or --file work.json (one of them).")
    raw = a.data if a.data is not None else Path(a.file).read_text(encoding="utf-8") if a.file else "{}"
    try:
        data = json.loads(raw)
    except ValueError as e:
        fail(f"the work isn't valid JSON: {e}")
    if not isinstance(data, dict):
        fail("the work must be a JSON object, with the keys the step lists under Save.")
    if SECRET.search(raw):
        fail("this looks like it contains a private key or token. Nothing was saved. Keep secrets out of the project file; note where the key file lives instead.")
    known = {o["key"] for o in s["output"]}
    extra = [k for k in data if k not in known]
    if extra:
        fail(f"{', '.join(extra)}: not a key of {a.step}. It saves: {', '.join(known)}.")
    rec = p["steps"].setdefault(a.step, {})
    today = date.today().isoformat()
    another_week = "week" in data and data["week"] != rec.get("data", {}).get("week")
    if s.get("repeats") and rec.get("status") == "done" and (rec.get("doneOn", today) != today or another_week):
        # A new round: keep the last one whole instead of writing over it.
        rec.setdefault("history", []).append({"date": rec.get("doneOn", today), "data": rec.get("data", {})})
        rec.update(data={}, status="started")
    merged = {**rec.get("data", {}), **data}
    merged = {k: v for k, v in merged.items() if v is not None}
    if a.done:
        empty = [o["key"] for o in s["output"] if o["required"] and merged.get(o["key"]) in (None, "", [], {})]
        if empty:
            fail(f"not done yet: {', '.join(empty)} still empty. Nothing was saved; send them, or leave out --done.")
    if a.step == "s1-decide" and "decision" in merged:
        d = str(merged["decision"]).strip().lower()
        if d not in ("go", "test", "drop"):
            fail("decision must be go, test or drop.")
        if d == "test" and a.done:
            fail("the test hasn't decided it yet. Save it without --done, run the test, then save decision go or drop. Nothing was saved.")
    if a.step == "s2-pick-start" and "track" in merged:
        if merged["track"] not in ("template", "custom"):
            fail("track must be template or custom.")
        p["track"] = merged["track"]
    rec["data"] = merged
    rec["status"] = "done" if a.done or rec.get("status") == "done" else "started"
    if a.done:
        rec["doneOn"] = date.today().isoformat()
    rec.pop("why", None)
    write(folder, p)
    print(f"Saved {a.step} ({rec['status']}).")
    print(what_next(p))


def cmd_track(a):
    folder, p = load(a)
    p["track"] = a.track
    write(folder, p)
    print(f"Track: {a.track}. Next: {(next_step(p) or {'id': 'nothing left'})['id']}")


def cmd_skip(a):
    folder, p = load(a)
    step_or_fail(a.step)
    p["steps"].setdefault(a.step, {}).update(status="skipped", why=a.why)
    write(folder, p)
    print(f"Skipped {a.step}. Next: {(next_step(p) or {'id': 'nothing left'})['id']}")


def cmd_history(a):
    _, p = load(a)
    step_or_fail(a.step)
    rec = p["steps"].get(a.step, {})
    rounds = rec.get("history", []) + ([{"date": rec.get("doneOn", "now"), "data": rec["data"]}] if rec.get("data") else [])
    if not rounds:
        print("Nothing saved for this step yet.")
    for h in rounds[-12:]:
        print(f"{h['date']}\n{readable(h['data'])}\n")


def cmd_rename(a):
    folder, p = load(a)
    if not a.name.strip():
        fail("the new name is empty.")
    old, p["name"] = p["name"], a.name.strip()
    write(folder, p)
    print(f"Renamed {old} to {p['name']} in the plan. In the app itself, change APP_DISPLAY_NAME in Config/App.xcconfig.")


def cmd_note(a):
    folder, p = load(a)
    if SECRET.search(a.text):
        fail("this looks like it contains a private key or token. Nothing was saved.")
    p.setdefault("notes", []).append({"date": date.today().isoformat(), "text": a.text})
    write(folder, p)
    print("Noted.")


def cmd_steps(a):
    found = find(a.dir)
    p = load(a)[1] if found else None
    for s in on_track(p) if p else DATA["steps"]:
        print(f"{state(p, s['id']) if p else '':8} {s['id']:20} {s['title']}  [{s['skill']}]" + ("" if p or len(s["tracks"]) > 1 else f"  ({s['tracks'][0]} track)"))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--dir", default=".", help="the app's folder (default: here)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("init", parents=[common]); c.add_argument("--name", required=True); c.add_argument("--idea"); c.add_argument("--track", choices=("template", "custom")); c.add_argument("--start-at"); c.set_defaults(fn=cmd_init)
    c = sub.add_parser("status", parents=[common]); c.set_defaults(fn=cmd_status)
    c = sub.add_parser("steps", parents=[common]); c.set_defaults(fn=cmd_steps)
    c = sub.add_parser("step", parents=[common]); c.add_argument("step", nargs="?"); c.set_defaults(fn=cmd_step)
    c = sub.add_parser("save", parents=[common]); c.add_argument("step"); c.add_argument("--data"); c.add_argument("--file"); c.add_argument("--done", action="store_true"); c.set_defaults(fn=cmd_save)
    c = sub.add_parser("track", parents=[common]); c.add_argument("track", choices=("template", "custom")); c.set_defaults(fn=cmd_track)
    c = sub.add_parser("skip", parents=[common]); c.add_argument("step"); c.add_argument("--why", required=True); c.set_defaults(fn=cmd_skip)
    c = sub.add_parser("history", parents=[common]); c.add_argument("step"); c.set_defaults(fn=cmd_history)
    c = sub.add_parser("rename", parents=[common]); c.add_argument("name"); c.set_defaults(fn=cmd_rename)
    c = sub.add_parser("note", parents=[common]); c.add_argument("text"); c.set_defaults(fn=cmd_note)
    a = ap.parse_args()
    try:
        a.fn(a)
    except OSError as e:
        fail(str(e))


if __name__ == "__main__":
    main()
