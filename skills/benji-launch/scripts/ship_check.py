#!/usr/bin/env python3
"""Looks through an iPhone app's folder for what gets apps rejected or ships them broken. Reads only.

  ship_check.py [app folder]            default: this folder
  ship_check.py . --online              also open the Terms, Privacy and Support links

Made for the starter apps and any app made from them; on other Xcode or Expo projects it runs the checks that still apply.
FIX means don't submit yet. LOOK means a person has to decide. It can't see App Store Connect or judge the design:
use the review checklist in templates-app-store.md for the rest. Exit code 1 when anything needs fixing.
"""
import argparse
import base64
import hashlib
import json
import plistlib
import re
import struct
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve()
CATALOGUE = HERE.parents[2] / "benji-build/data/templates.json"
SKIP_DIRS = {"node_modules", ".git", "Pods", "DerivedData", ".build", "build", ".expo", "dist"}
SECRETS = [("a private key", r"-----BEGIN (?:[A-Z]+ )?PRIVATE KEY-----"), ("a RevenueCat secret key", r"\bsk_[A-Za-z0-9]{16,}"),
           ("an AI provider key", r"\bsk-[A-Za-z0-9_-]{20,}"), ("a GitHub token", r"\bgh[pousr]_[A-Za-z0-9]{30,}"), ("an AWS key", r"\bAKIA[0-9A-Z]{16}\b"),
           ("a Google API key", r"\bAIza[0-9A-Za-z_-]{35}"), ("an AI provider key", r"\bxai-[A-Za-z0-9]{20,}"), ("a Slack token", r"\bxox[abprs]-[A-Za-z0-9-]{10,}")]
JWT = re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.(eyJ[A-Za-z0-9_-]{10,})\.[A-Za-z0-9_-]{10,}")
EXAMPLES = re.compile(r"example\.com|com\.example|com\.benjiapp|yourname|yourcompany|yourdomain|yourapp|\bcom\.you\.", re.I)
# What the code asks for -> the Info.plist texts that allow it (any one of them).
PERMISSIONS = [
    ("the camera", r"AVCaptureDevice\.(?:requestAccess|default|DiscoverySession)\b(?![^\n]*\.audio)|sourceType\s*=\s*\.camera|DataScannerViewController|VNDocumentCameraViewController", ["NSCameraUsageDescription"]),
    ("the microphone", r"\brequestRecordPermission\b|AVCaptureDevice[^\n]*\.audio\b|\bAVAudioRecorder\(|\.inputNode\b", ["NSMicrophoneUsageDescription"]),
    ("speech recognition", r"\bSFSpeechRecognizer\b", ["NSSpeechRecognitionUsageDescription"]),
    ("the photo library", r"\bPHPhotoLibrary\b|\bUIImageWriteToSavedPhotosAlbum\b", ["NSPhotoLibraryUsageDescription", "NSPhotoLibraryAddUsageDescription"]),
    ("the location", r"\bCLLocationManager\b|\bCLLocationUpdate\b", ["NSLocationWhenInUseUsageDescription"]),
    ("Apple Health", r"\bHKHealthStore\b", ["NSHealthShareUsageDescription", "NSHealthUpdateUsageDescription"]),
    ("tracking", r"\bATTrackingManager\b", ["NSUserTrackingUsageDescription"]),
    ("contacts", r"\bCNContactStore\b", ["NSContactsUsageDescription"]),
    ("motion and steps", r"\bCMPedometer\b|\bCMMotionActivityManager\b", ["NSMotionUsageDescription"]),
    ("the calendar", r"\bEKEventStore\b", ["NSCalendarsFullAccessUsageDescription", "NSCalendarsWriteOnlyAccessUsageDescription", "NSCalendarsUsageDescription", "NSRemindersFullAccessUsageDescription"]),
    ("Face ID", r"\bLAContext\b", ["NSFaceIDUsageDescription"]),
]
REASON_APIS = {
    "NSPrivacyAccessedAPICategoryUserDefaults": r"\bUserDefaults\b|@AppStorage\b",
    "NSPrivacyAccessedAPICategoryFileTimestamp": r"\bcreationDateKey\b|\bcontentModificationDateKey\b|\[\.(?:creationDate|modificationDate)\]|FileAttributeKey\.(?:creationDate|modificationDate)|\bfileModificationDate\(|\bfstat\(",
    "NSPrivacyAccessedAPICategorySystemBootTime": r"\bsystemUptime\b|\bmach_absolute_time\b",
    "NSPrivacyAccessedAPICategoryDiskSpace": r"\bvolumeAvailableCapacity|\[?\.systemFreeSize\b|\[\.systemSize\]|FileAttributeKey\.systemSize",
}
out = {"FIX": [], "LOOK": [], "ok": []}


def add(level, text):
    out[level].append(text)


def files(root, suffixes):
    for f in root.rglob("*"):
        if f.suffix.lower() in suffixes and f.is_file() and not SKIP_DIRS & set(f.relative_to(root).parts):
            yield f


def read(f):
    return f.read_text(encoding="utf-8", errors="replace")


def xcconfig(f, seen=()):
    """The values Xcode would use: top to bottom, following includes, and the last one wins even when it's blank."""
    values = {}
    for line in read(f).splitlines() if f.is_file() and f not in seen else []:
        inc = re.match(r'^\s*#include\??\s*"([^"]+)"', line)
        if inc:
            values.update(xcconfig((f.parent / inc.group(1)).resolve(), (*seen, f)))
        m = re.match(r"^\s*([A-Z0-9_]+)(?:\[[^\]]*\])*\s*=\s*(.*?)\s*(?://.*)?$", line)
        if m:
            values[m.group(1)] = m.group(2)
    return values


def strip_comments(text):
    return re.sub(r"/\*.*?\*/", "", re.sub(r"(?<!:)//.*", "", text), flags=re.S)


def strip_line_comments(text):
    """Blank out comments but keep every position, so line numbers stay right."""
    return re.sub(r"(?<!:)//.*", lambda m: " " * len(m.group(0)), text)


def tracked(root, f):
    r = subprocess.run(["git", "-C", str(root), "ls-files", "--error-unmatch", str(f)], capture_output=True)
    return r.returncode == 0


def png_info(f):
    b = f.read_bytes()[:33]
    if b[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    w, h = struct.unpack(">II", b[16:24])
    return w, h, b[25] in (4, 6)


def where(root, f, text=None, at=None):
    return f"{f.relative_to(root)}" + (f":{text.count(chr(10), 0, at) + 1}" if at is not None else "")


def check_config(root, apps):
    f = root / "Config/App.xcconfig"
    if not f.is_file():
        add("LOOK", "No Config/App.xcconfig, so the name, ids and links weren't checked (this isn't a starter app).")
        return
    c = xcconfig(f)
    name, bundle = c.get("APP_DISPLAY_NAME", ""), c.get("APP_BUNDLE_ID", "")
    if not name or name in {a["name"] for a in apps} | {"Starter App"}:
        add("FIX", f"The app is still called {name or 'nothing'}, the starter app's name (APP_DISPLAY_NAME).")
    if not bundle or EXAMPLES.search(bundle):
        add("FIX", f"The bundle id is still an example: {bundle or 'empty'} (APP_BUNDLE_ID). It is permanent once used, so set the user's own.")
    pbx = next(root.glob("*.xcodeproj/project.pbxproj"), None)
    if not c.get("APP_TEAM_ID") and not (pbx and re.search(r"DEVELOPMENT_TEAM = \"?[A-Z0-9]{10}\b", read(pbx))):
        add("FIX", "No Apple team id (APP_TEAM_ID in Config/App.xcconfig): the app can't be signed for the App Store without one. It's on developer.apple.com under Membership.")
    for key, label in (("APP_VERSION", "version"), ("APP_BUILD", "build number")):
        v = c.get(key, "")
        if not re.fullmatch(r"\d+(\.\d+){0,2}", v) or not re.search(r"[1-9]", v):
            add("FIX", f"The {label} is {v or 'empty'} ({key}). Apple takes numbers and dots only, such as 1.0.0, and more than zero.")
    for key, label in (("SUPPORT_EMAIL", "support email"), ("TERMS_URL", "Terms link"), ("PRIVACY_URL", "Privacy link")):
        if not c.get(key) or EXAMPLES.search(c[key]):
            add("FIX", f"The {label} is still {c.get(key) or 'empty'} ({key}).")
    if not any(re.search(k, " ".join(out["FIX"])) for k in ("APP_", "URL", "SUPPORT")):
        add("ok", f"Identity: {name}, {bundle}, version {c.get('APP_VERSION')} ({c.get('APP_BUILD')})")
    secret = root / "Config/Secrets.xcconfig"
    key = c.get("REVENUECAT_API_KEY", "")
    if not key and xcconfig(secret).get("REVENUECAT_API_KEY"):
        add("FIX", 'Config/Secrets.xcconfig has the RevenueCat key, but the app never gets it, so Pro would be free for everyone. Config/App.xcconfig must end with: #include? "Secrets.xcconfig"')
    elif not key or key == "appl_your_public_key":
        add("FIX", "No RevenueCat key, so the app would ship with practice purchases: everyone gets Pro free and App Review rejects it. Put the public iOS key in Config/Secrets.xcconfig.")
    elif key.startswith("sk_"):
        add("FIX", "Config holds a RevenueCat SECRET key. Remove it, revoke it in RevenueCat, and use the public iOS key that starts with appl_.")
    elif key.startswith("test_"):
        add("FIX", "The RevenueCat key is a Test Store key. Real purchases need the public iOS key that starts with appl_.")
    elif not key.startswith("appl_"):
        add("FIX", "The RevenueCat key doesn't look like a public iOS key (they start with appl_).")
    else:
        add("ok", "RevenueCat: public iOS key set")
    if secret.is_file() and tracked(root, secret):
        add("LOOK", "Config/Secrets.xcconfig is in git. The public key isn't a secret, but keep this file ignored so a real one never slips in.")


def check_icon(root, apps):
    here = lambda pattern: [d for d in root.rglob(pattern) if not SKIP_DIRS & set(d.relative_to(root).parts)]
    sets = here("AppIcon.appiconset")
    icons = [f for d in sets for f in d.glob("*.png")]
    known = {h for a in apps for h in a.get("iconHashes", [])}
    others = [f for d in here("*.appiconset") if d not in sets for f in d.glob("*.png") if hashlib.sha256(f.read_bytes()).hexdigest() in known]
    if others:
        add("LOOK", f"{len(others)} of the icons people can choose are still the starter app's ({where(root, others[0])}{' and more' if len(others) > 1 else ''}). Replace them, or take the icon choice out.")
    if not icons and here("*.icon"):
        add("LOOK", "The app icon is an Icon Composer file, which this can't look inside. Check it's yours.")
        return
    if not icons:
        if sets or (root / "Config/App.xcconfig").is_file():
            add("FIX", "No app icon image in Assets.xcassets/AppIcon.")
        return
    bad = False
    for f in icons:
        info = png_info(f)
        if hashlib.sha256(f.read_bytes()).hexdigest() in known:
            add("FIX", f"The app icon is still the starter app's ({where(root, f)})."); bad = True
        if info and info[2]:
            add("FIX", f"The icon file has a transparency channel ({where(root, f)}). Apple rejects transparent icons: export it without alpha."); bad = True
    if not any((png_info(f) or (0, 0))[0] == 1024 for f in icons):
        add("FIX", "No 1024 × 1024 app icon."); bad = True
    if not bad:
        add("ok", "App icon: 1024 × 1024, no transparency, not the starter app's")


def check_code(root, apps):
    names = {a["name"] for a in apps}
    config = xcconfig(root / "Config/App.xcconfig")
    try:
        started_from = json.loads(read(root / "benji/starter-app.json"))["app"]
    except (OSError, ValueError, KeyError, TypeError):
        started_from = None
    ours = next((a for a in apps if a["folder"] == started_from), None) or next((a for a in apps if (root / a["project"]).exists()), None)
    leftovers, placeholders, maybe, labels = [], [], [], False
    code = ""
    for f in files(root, {".swift", ".ts", ".tsx", ".js", ".strings", ".xcstrings", ".json"}):
        rel = f.relative_to(root)
        if rel.parts[0] in ("benji", "docs") or f.name in ("package-lock.json", "Contents.json") or f.stat().st_size > 3_000_000:
            continue
        raw = read(f)
        text = strip_comments(raw) if f.suffix in (".swift", ".ts", ".tsx", ".js") else raw
        code += text + "\n" if f.suffix != ".json" else ""
        labels = labels or bool(f.suffix != ".json" and re.search(r'"(?:[^"\n]{0,40}[?|·•] )?restore(?: (?:my )?(?:purchases?|subscription|plan))?(?: \|[^"\n]*)?"', text, flags=re.I))
        if ours and config.get("APP_DISPLAY_NAME") != ours["name"] and f.name != "AppConfig.swift":
            for m in re.finditer(r'"[^"\n]*\b' + re.escape(ours["name"]) + r'\b[^"\n]*"', text):
                leftovers.append(where(root, f, raw, raw.find(m.group(0))))
        for m in re.finditer(r'"[^"\n]*(lorem ipsum|coming soon|placeholder text|TODO:|FIXME)[^"\n]*"', text, flags=re.I):
            sentence = m.group(1).lower() == "coming soon" and len(m.group(0)) > 24
            (maybe if sentence else placeholders).append(where(root, f, raw, raw.find(m.group(0))))
    if ours and config.get("APP_DISPLAY_NAME") != ours["name"]:
        for f in files(root, {".plist"}):
            text = read(f)
            leftovers += [where(root, f, text, m.start()) for m in re.finditer(r"<string>[^<]*\b" + re.escape(ours["name"]) + r"\b[^<]*</string>", text)]
    claims = [where(root, f, text, text.find(c)) for f in files(root, {".swift"}) for text in [read(f)] for a in apps for c in a.get("sampleClaims", []) if c in text]
    claims += [where(root, f, text, m.start()) for f in files(root, {".swift", ".ts", ".tsx", ".js"}) for text in [read(f)] for m in [re.search(r'"[^"\n]*\b[Ss]ample (?:review|quote)\b[^"\n]*"', strip_line_comments(text))] if m]
    if claims:
        add("FIX", f"Made-up reviews or figures from the starter app are still in: {', '.join(sorted(set(claims)))}. Shipping them is a fake review: use real ones, with permission, or take that part out.")
    if leftovers:
        add("LOOK", f"The starter app's name ({ours['name']}) is still in the text at {', '.join(leftovers)}. Change every one people can see; it can stay only where it's an ordinary word.")
    if placeholders:
        add("FIX", f"Unfinished text: {', '.join(placeholders[:12])}")
    if maybe:
        add("LOOK", f"Text says something is coming soon: {', '.join(maybe[:12])}. Apple rejects apps that promise unfinished features.")
    if ours and re.search(r"scripts/rebrand\.sh", read(root / "README.md") if (root / "README.md").is_file() else ""):
        add("LOOK", "README.md is still the starter app's. It never ships, but replace it before sharing the code with anyone allowed to see it.")
    native = any(root.glob("*.xcodeproj")) and code
    if native:
        if re.search(r"Purchase|Paywall|StoreKit", code):
            if labels:
                add("ok", "There is a Restore button text. Try it on a phone")
            elif re.search(r"\bRestoreButton\b|\bPaywallView\(|\brestore\w*\(", code, flags=re.I):
                add("LOOK", "The code can restore purchases, but no button text says Restore. Apple requires a visible one on the paywall or in Settings.")
            else:
                add("FIX", "No Restore Purchases anywhere. Apple requires it for subscriptions.")
        check_permissions(root, code)
        check_privacy(root, code)


def check_permissions(root, code):
    told = " ".join(read(f) for f in [*files(root, {".plist"}), *root.glob("*.xcodeproj/project.pbxproj")])
    asks = [(what, keys) for what, p, keys in PERMISSIONS if re.search(p, code)]
    for what, keys in asks:
        if not any(k in told for k in keys):
            add("FIX", f"The app uses {what} but Info.plist has no {keys[0]}. iOS closes the app the moment it asks: add one sentence saying why.")
    if asks and not any("iOS closes the app" in x for x in out["FIX"]):
        add("ok", f"Permission texts: present for {', '.join(w for w, _ in asks)}")


def service_role(text):
    for m in JWT.finditer(text):
        try:
            if json.loads(base64.urlsafe_b64decode(m.group(1) + "=" * (-len(m.group(1)) % 4))).get("role") == "service_role":
                return True
        except (ValueError, AttributeError):
            pass
    return False


def check_privacy(root, code):
    used = [k for k, p in REASON_APIS.items() if re.search(p, code)]
    manifests = [f for f in root.rglob("PrivacyInfo.xcprivacy") if not SKIP_DIRS & set(f.relative_to(root).parts)]
    if not manifests:
        if used:
            add("FIX", f"No PrivacyInfo.xcprivacy. Apple rejects uploads that use {', '.join(u.replace('NSPrivacyAccessedAPICategory', '') for u in used)} without one. A ready file is in benji-build/assets; add it to the app target in Xcode.")
        return
    declared = set()
    for f in manifests:
        try:
            declared |= {d.get("NSPrivacyAccessedAPIType") for d in plistlib.loads(f.read_bytes()).get("NSPrivacyAccessedAPITypes", [])}
        except Exception:
            add("FIX", f"{where(root, f)} isn't a readable plist.")
            return
    missing = [u for u in used if u not in declared]
    if missing:
        add("FIX", f"PrivacyInfo.xcprivacy doesn't declare: {', '.join(missing)}. Add each with one of Apple's approved reasons.")
    pbx = next(root.glob("*.xcodeproj/project.pbxproj"), None)
    if pbx and "PrivacyInfo.xcprivacy in Resources" not in read(pbx) and "PBXFileSystemSynchronizedRootGroup" not in read(pbx):
        add("FIX", "PrivacyInfo.xcprivacy exists but isn't part of the app target, so it won't ship.")
    elif not missing:
        add("ok", "Privacy manifest: present and covers what the code uses")
    analytics = re.search(r"import (Mixpanel|PostHog|FirebaseAnalytics|Amplitude|FBSDKCoreKit|FacebookCore|AppsFlyerLib|Adjust)", code)
    if analytics:
        add("LOOK", f"The app sends data to {analytics.group(1)}: make the App Privacy answers in App Store Connect, the manifest and the privacy policy all say so.")


def check_secrets(root):
    found = []
    for f in root.rglob("*"):
        if not f.is_file() or SKIP_DIRS & set(f.relative_to(root).parts):
            continue
        if f.suffix.lower() in (".p8", ".p12", ".mobileprovision") or (f.name.startswith(".env") and not f.name.endswith((".example", ".sample", ".template"))):
            level = "FIX" if tracked(root, f) else "LOOK"
            add(level, f"{where(root, f)} is a private file" + (" and it is in git. Remove it from git and replace the key." if level == "FIX" else ". Keep it outside the app folder."))
        elif f.suffix.lower() in (".swift", ".ts", ".tsx", ".js", ".json", ".plist", ".xcconfig", ".yml", ".yaml", ".md", ".sh", ".txt", ".strings", ".xcstrings", "") and f.stat().st_size < 2_000_000:
            text = read(f)
            found += [f"{what} in {where(root, f)}" for what, p in SECRETS if re.search(p, text) and not (p.startswith(r"\bAIza") and f.name == "GoogleService-Info.plist")]
            found += [f"a Supabase service_role key in {where(root, f)}"] if service_role(text) else []
    for x in found:
        add("FIX", f"There is {x}. Anyone can read what ships in an app: remove it and replace the key where it was made.")
    if not found:
        add("ok", "Private keys: none of the kinds this knows")


def check_links(root):
    c = xcconfig(root / "Config/App.xcconfig")
    for key, label in (("TERMS_URL", "Terms"), ("PRIVACY_URL", "Privacy")):
        url = c.get(key, "")
        if not url or EXAMPLES.search(url):
            continue
        r = subprocess.run(["curl", "-sSL", "-o", "/dev/null", "-w", "%{http_code}", "--max-time", "20", "--proto", "=https", f"https://{url}"], capture_output=True, text=True)
        add("ok" if r.stdout == "200" else "FIX", f"{label} page https://{url} " + ("opens" if r.stdout == "200" else f"doesn't open ({r.stdout if r.stdout != '000' else 'no answer'}). Apple's reviewer opens it."))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder", nargs="?", default="."); ap.add_argument("--online", action="store_true"); ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    root = Path(a.folder).expanduser().resolve()
    if not (any(root.glob("*.xcodeproj")) or any(root.glob("*.xcworkspace")) or (root / "app.json").is_file() or (root / "app.config.js").is_file() or (root / "app.config.ts").is_file()):
        print(f"Error: {root} isn't an app folder (no Xcode project or Expo config in it).", file=sys.stderr)
        sys.exit(2)
    apps = json.loads(read(CATALOGUE)) if CATALOGUE.is_file() else []
    check_config(root, apps)
    check_icon(root, apps)
    check_code(root, apps)
    check_secrets(root)
    if a.online:
        check_links(root)
    if a.json:
        print(json.dumps(out, ensure_ascii=False, indent=2))
    else:
        for level in ("FIX", "LOOK", "ok"):
            for x in out[level]:
                print(f"{level:5}{x}")
        print(f"\n{len(out['FIX'])} to fix, {len(out['LOOK'])} to look at." + ("" if out["FIX"] else " That's everything this script can see. It isn't Apple's review: go through the review checklist next."))
    sys.exit(1 if out["FIX"] else 0)


if __name__ == "__main__":
    main()
