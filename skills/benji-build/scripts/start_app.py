#!/usr/bin/env python3
"""Copies a starter app into a new folder and makes it the user's own.

  start_app.py list                                   every app: folder, name, ready or not, niche, [tags]
  start_app.py readme habit-tracker                   what that app has: screens, plans, free limits
  start_app.py habit-tracker ~/Apps/tiny-wins --name "Tiny Wins" --bundle com.you.tinywins
               [--accent "#1F6F5F"] [--accent-dark "#7FB8A6"] [--team ABCDE12345] [--email you@you.com]
               [--terms you.com/terms] [--privacy you.com/privacy]
               [--from <a local copy of the templates>] [--no-check]

Without --from it downloads the app with the user's own GitHub access. The new folder must be new,
or hold nothing but the plan (benji/, docs/, .git).
What it does: copies the app and its licence, fills in Config/App.xcconfig, adds the privacy manifest Apple requires,
then type-checks the result. It never touches the templates themselves. Python 3.9+, macOS.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import uuid
from pathlib import Path

HERE = Path(__file__).resolve().parent
APPS = {a["folder"]: a for a in json.loads((HERE.parent / "data/templates.json").read_text(encoding="utf-8"))}
MANIFEST = HERE.parent / "assets/PrivacyInfo.xcprivacy"
REPO = os.environ.get("BENJI_TEMPLATES_REPO", "https://github.com/Benji-App-Studio/starter-app-templates.git")
BRANCH = os.environ.get("BENJI_TEMPLATES_BRANCH", "swift-native")
SKIP = {"xcuserdata", "DerivedData", ".build", ".DS_Store", "Secrets.xcconfig", ".git"}


def fail(msg):
    print(f"Error: {msg}", file=sys.stderr)
    sys.exit(2)


def run(cmd, **kw):
    return subprocess.run(cmd, text=True, capture_output=True, **kw)


def is_native(folder):
    return (folder / "Config/App.xcconfig").is_file() and any(folder.glob("*.xcodeproj"))


def download(app, tmp):
    env = {**os.environ, "GIT_TERMINAL_PROMPT": "0"}
    dest = Path(tmp) / "templates"
    r = run(["git", "clone", "--quiet", "--depth", "1", "--branch", BRANCH, "--filter=blob:none", "--sparse", REPO, str(dest)], env=env)
    if r.returncode == 0:
        r = run(["git", "-C", str(dest), "sparse-checkout", "set", app], env=env)
    if r.returncode != 0:
        fail(f"couldn't download the starter apps from {REPO} (branch {BRANCH}).\n{r.stderr.strip()}\n"
             "They come with the membership. Check that the user's GitHub account was given access and that git is signed in "
             "(gh auth login, then gh auth setup-git). Already have a copy? Add --from <its folder>.")
    return dest


def local(source, app, tmp):
    """A folder with the native apps in it, or a git checkout of the templates on any branch."""
    source = Path(source).expanduser().resolve()
    if is_native(source / app):
        return source
    for ref in (f"origin/{BRANCH}", BRANCH):
        if run(["git", "-C", str(source), "cat-file", "-e", f"{ref}:{app}/project.yml"]).returncode == 0:
            dest = Path(tmp) / "templates"
            dest.mkdir()
            tar = Path(tmp) / "templates.tar"
            r = run(["git", "-C", str(source), "archive", "-o", str(tar), ref, app, "LICENSE.md"])
            if r.returncode:
                fail(r.stderr.strip())
            subprocess.run(["tar", "-xf", str(tar), "-C", str(dest)], check=True)
            return dest
    fail(f"no native {app} app in {source}. The Swift apps are on the {BRANCH} branch: git -C '{source}' fetch origin {BRANCH}")


def set_name(config, name):
    text = config.read_text(encoding="utf-8")
    new = re.sub(r"^APP_DISPLAY_NAME =.*$", lambda _: f"APP_DISPLAY_NAME = {name}", text, count=1, flags=re.M)
    config.write_text(new, encoding="utf-8")


def use_new_name_in_permissions(folder, old):
    """Permission messages name the app. Point them at the setting so they follow the new name."""
    changed = 0
    for f in [folder / "project.yml", *folder.glob("**/Info.plist")]:
        lines = f.read_text(encoding="utf-8").split("\n")
        for i, line in enumerate(lines):
            yaml = f.name == "project.yml" and "UsageDescription:" in line
            plist = f.name == "Info.plist" and i and "UsageDescription</key>" in lines[i - 1]
            if yaml or plist:
                new = re.sub(rf"\b{re.escape(old)}\b", "$(APP_DISPLAY_NAME)", line)
                if yaml and new != line and not re.search(r'UsageDescription: "', new):
                    key, value = new.split(": ", 1)
                    new = f'{key}: "{value}"'
                changed += new != line
                lines[i] = new
        f.write_text("\n".join(lines), encoding="utf-8")
    return changed


def add_privacy_manifest(folder):
    """Apple rejects uploads that use UserDefaults without declaring why. The apps save settings with it."""
    if any(folder.glob("Sources/**/PrivacyInfo.xcprivacy")):
        return "already there"
    pbx = next(folder.glob("*.xcodeproj")) / "project.pbxproj"
    text = pbx.read_text(encoding="utf-8")
    build = re.search(r"^\t\t([0-9A-F]{24}) /\* Assets\.xcassets in Resources \*/ = .*fileRef = ([0-9A-F]{24}).*\n", text, flags=re.M)
    if not build:
        return None
    bid, fid = build.groups()
    new_b, new_f = (uuid.uuid4().hex[:24].upper() for _ in range(2))
    name = "PrivacyInfo.xcprivacy"
    edits = [
        (build.group(0), f"\t\t{new_b} /* {name} in Resources */ = {{isa = PBXBuildFile; fileRef = {new_f} /* {name} */; }};\n"),
        (re.search(rf"^\t\t{fid} /\* Assets\.xcassets \*/ = .*\n", text, flags=re.M),
         f"\t\t{new_f} /* {name} */ = {{isa = PBXFileReference; lastKnownFileType = text.xml; path = {name}; sourceTree = \"<group>\"; }};\n"),
        (re.search(rf"^\t\t\t\t{fid} /\* Assets\.xcassets \*/,\n", text, flags=re.M), f"\t\t\t\t{new_f} /* {name} */,\n"),
        (re.search(rf"^\t\t\t\t{bid} /\* Assets\.xcassets in Resources \*/,\n", text, flags=re.M), f"\t\t\t\t{new_b} /* {name} in Resources */,\n"),
    ]
    for old, new in edits:
        if old is None:
            return None
        old = old if isinstance(old, str) else old.group(0)
        text = text.replace(old, old + new, 1)
    pbx.write_text(text, encoding="utf-8")
    shutil.copy(MANIFEST, next(folder.glob("Sources/**/Assets.xcassets")).parent / name)
    return "added"


def readme(argv):
    ap = argparse.ArgumentParser(prog="start_app.py readme")
    ap.add_argument("app", choices=sorted(APPS), metavar="app"); ap.add_argument("--from", dest="source")
    a = ap.parse_args(argv)
    with tempfile.TemporaryDirectory() as tmp:
        root = local(a.source, a.app, tmp) if a.source else download(a.app, tmp)
        print("(Where this names other apps, it records the team's research. Never copy their names, text, layout or art.)\n")
        print((root / a.app / "README.md").read_text(encoding="utf-8"))


def own_readme(folder, app, name):
    guide = "- Your accounts, step by step (App Store Connect, Superwall, Supabase, Mixpanel): `SETUP.md`\n" if (folder / "SETUP.md").is_file() else ""
    (folder / "README.md").write_text(f"# {name}\n\nAn iPhone app. Open the `.xcodeproj` in Xcode 26 or newer and press Run.\n\n- Name, ids, links and colour: `Config/App.xcconfig`\n"
                   "- RevenueCat public key: `Config/Secrets.xcconfig` (copy `Secrets.example.xcconfig`)\n- Type-check: `scripts/check.sh`\n- How the app is built: `AGENTS.md`\n- The plan: `benji/PLAN.md`\n" + guide, encoding="utf-8")
    (folder / "benji").mkdir(exist_ok=True)
    (folder / "benji/starter-app.json").write_text(json.dumps({"app": app["folder"]}) + "\n", encoding="utf-8")


def point_agents_at_plan(folder):
    f = folder / "AGENTS.md"
    text = f.read_text(encoding="utf-8") if f.is_file() else "# Notes for AI coding agents\n"
    f.write_text(text.rstrip() + "\n\n## This app's plan\n\nRead `benji/PLAN.md` (decisions so far) and `docs/spec.md` (what to build) when they exist, before changing code. "
                 "`README.md` here is new. The starter app's own page, with its screens and limits, is printed by the benji-build skill: `start_app.py readme <app>`, with the app named in `benji/starter-app.json`. "
                 "Work in small steps, run `scripts/check.sh` after each, and commit each one that works.\n", encoding="utf-8")


def main():
    if sys.argv[1:] == ["list"]:
        for a in APPS.values():
            print(f"{a['folder']:16} {a['name']:12} {'ready' if a.get('ready') else '-':6} {a['niche']}  [{', '.join(a.get('tags', []))}]")
        print("\nready: the team built this app, ran it on an iPhone simulator and went through each screen. In brackets: words to match an idea with.")
        return
    if sys.argv[1:2] == ["readme"]:
        return readme(sys.argv[2:])
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("app"); ap.add_argument("folder")
    ap.add_argument("--name", required=True); ap.add_argument("--bundle", required=True)
    for o in ("accent", "accent-dark", "team", "email", "terms", "privacy"):
        ap.add_argument(f"--{o}")
    ap.add_argument("--from", dest="source"); ap.add_argument("--no-check", action="store_true")
    a = ap.parse_args()

    if a.app not in APPS:
        fail(f"no starter app called {a.app}. See them with: start_app.py list")
    name = a.name.strip()
    if not name or "\n" in name or "//" in name or "$(" in name:
        fail("the name can't be empty or contain a line break, // or $( (Xcode's settings file would misread it).")
    if len(name) > 30:
        fail(f"that name has {len(name)} characters; the App Store allows 30.")
    if not re.fullmatch(r"[A-Za-z][A-Za-z0-9-]*(\.[A-Za-z0-9-]+)+", a.bundle):
        fail("a bundle id looks like com.yourname.yourapp: letters, digits, dashes and dots.")
    if re.search(r"^com\.(example|benjiapp|you)\b|yourname|yourcompany|yourdomain|yourapp", a.bundle, flags=re.I):
        fail("use the user's own bundle id, not an example one. It is permanent once the app is in App Store Connect.")
    for key in ("accent", "accent_dark"):
        v = getattr(a, key)
        if v and not re.fullmatch(r"#?[0-9A-Fa-f]{6}", v):
            fail("colours look like #1F6F5F.")
    if a.team and not re.fullmatch(r"[A-Z0-9]{10}", a.team):
        fail("an Apple team id is 10 capital letters and digits.")
    for key in ("email", "terms", "privacy"):
        v = getattr(a, key)
        if v and re.search(r"[|&\\\s]", v):
            fail(f"--{key} has a character the settings file can't hold: {v}")
    target = Path(a.folder).expanduser().resolve()
    if target.exists() and not target.is_dir():
        fail(f"{target} is a file. Pick a new folder; nothing was changed.")
    # The plan may already be there; anything else means the folder is in use.
    if target.exists() and any(p.name not in ("benji", "docs", ".git", ".claude", ".DS_Store") for p in target.iterdir()):
        fail(f"{target} already has files in it. Pick a new folder; nothing was changed.")

    with tempfile.TemporaryDirectory() as tmp:
        root = local(a.source, a.app, tmp) if a.source else download(a.app, tmp)
        if not is_native(root / a.app):
            fail(f"{a.app} isn't in the templates that were found.")
        shutil.copytree(root / a.app, target, dirs_exist_ok=True, ignore=lambda _, names: [n for n in names if n in SKIP])
        if (root / "LICENSE.md").is_file():
            shutil.copy(root / "LICENSE.md", target / "LICENSE-starter-app.md")

    args = ["--bundle", a.bundle]
    for flag, v in (("--accent", a.accent), ("--accent-dark", a.accent_dark), ("--team", a.team), ("--email", a.email), ("--terms", a.terms), ("--privacy", a.privacy)):
        if v:
            args += [flag, re.sub(r"^https?://", "", v) if flag in ("--terms", "--privacy") else v]
    r = run(["bash", str(target / "scripts/rebrand.sh"), *args])
    if r.returncode:
        fail(f"the rebrand step stopped: {r.stderr.strip() or r.stdout.strip()}\nThe copy is in {target}.")
    set_name(target / "Config/App.xcconfig", name)
    use_new_name_in_permissions(target, APPS[a.app]["name"])
    own_readme(target, APPS[a.app], name)
    point_agents_at_plan(target)
    print(f"Copied {a.app} to {target} as {name} ({a.bundle})")
    manifest = add_privacy_manifest(target)
    print({"added": "Added the privacy manifest", "already there": "Privacy manifest: already there"}.get(
        manifest, "Privacy manifest: NOT added. Add PrivacyInfo.xcprivacy from this skill's assets folder to the app target in Xcode."))
    if not a.no_check:
        if not shutil.which("xcrun"):
            print("Type-check skipped: Xcode isn't on this computer.")
        else:
            r = run(["bash", str(target / "scripts/check.sh")])
            if r.returncode:
                print((r.stderr or r.stdout).strip()[-3000:])
                fail("the copy doesn't type-check. Run doctor.sh: the usual cause is an Xcode older than 26.")
            print("Type-check passed")
    left = [k for k, v in (("Apple team id", a.team), ("support email", a.email), ("Terms link", a.terms), ("Privacy link", a.privacy)) if not v]
    if left:
        print(f"Still the starter app's: {', '.join(left)}. Set them in Config/App.xcconfig before submitting.")
    if APPS[a.app].get("sampleClaims"):
        print("It shows sample reviews or figures that aren't real. Replace or remove them before anyone else gets the app: ship_check.py lists where.")
    if a.accent and not a.accent_dark:
        print("The dark-mode accent is still the starter app's: set ACCENT_DARK there too, usually a lighter version of the same colour.")
    print(f"Open it: open '{next(target.glob('*.xcodeproj'))}'")


if __name__ == "__main__":
    main()
