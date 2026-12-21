#!/bin/bash
# Checks this computer for what the skills use. Reads only: installs nothing, changes nothing, prints no keys.
#   doctor.sh            everything
#   doctor.sh build      only what building and running an app needs
want=${1:-all}
missing=0
ok()   { printf '  ok       %s\n' "$1"; }
need() { printf '  MISSING  %s\n           %s\n' "$1" "$2"; missing=$((missing + 1)); }
opt()  { printf '  later    %s\n           %s\n' "$1" "$2"; }
have() { command -v "$1" >/dev/null 2>&1; }

echo "Needed to plan"
if have python3 && python3 -c 'import sys; sys.exit(sys.version_info < (3, 9))' 2>/dev/null; then ok "python3 $(python3 -c 'import platform; print(platform.python_version())')"
else need "python3 3.9 or later" "Comes with Xcode's command line tools: xcode-select --install"; fi

echo "Needed to build"
if [ "$(uname)" != "Darwin" ]; then
  need "a Mac" "iPhone apps in Swift are built with Xcode, which only runs on a Mac. Planning, numbers, content and ads work anywhere."
else
  xcode=$(xcodebuild -version 2>/dev/null | awk 'NR==1 {print $2}')
  if [ -z "$xcode" ]; then
    need "Xcode 26 or later" "Install Xcode from the Mac App Store, open it once, then: sudo xcode-select -s /Applications/Xcode.app"
  elif [ "${xcode%%.*}" -lt 26 ] 2>/dev/null; then
    need "Xcode 26 or later (found $xcode)" "Update it in the Mac App Store. The starter apps use iOS 26."
  else
    ok "Xcode $xcode"
    sdk=$(xcrun --sdk iphonesimulator --show-sdk-version 2>/dev/null)
    if [ -n "$sdk" ]; then ok "iOS simulator SDK $sdk"; else need "the iOS platform" "Xcode > Settings > Components > iOS > Get"; fi
    if xcrun simctl list devices available 2>/dev/null | grep -q iPhone; then ok "an iPhone simulator"
    else need "an iPhone simulator" "Xcode > Settings > Components, or Window > Devices and Simulators"; fi
  fi
fi
if have git && git --version >/dev/null 2>&1; then ok "$(git --version)"; else need "git" "xcode-select --install"; fi
if have xcodegen; then ok "xcodegen"; else opt "xcodegen" "Only when adding files or targets to a starter app from outside Xcode: brew install xcodegen"; fi

if [ "$want" != "build" ]; then
  echo "Needed to publish and sell"
  if have asc; then ok "asc $(asc --version 2>/dev/null | awk '{print $1}')"
  else opt "asc (App Store Connect from the terminal)" "brew install asc, then follow the asc setup guide in benji-launch"; fi
  if have rc && rc version 2>/dev/null | grep -qi version; then ok "RevenueCat CLI (rc)"
  elif have revenuecat; then ok "RevenueCat CLI (revenuecat)"
  else opt "RevenueCat CLI" "brew install revenuecat/tap/rc. The RevenueCat website works too."; fi
  if have superwall; then ok "Superwall CLI"; else opt "Superwall CLI" "Only if paywalls are made in Superwall: npx superwall@latest"; fi
  echo "The user needs their own Apple Developer membership (99 USD a year) to publish. This script can't check that."
fi
echo
if [ "$missing" -gt 0 ]; then echo "$missing missing. Fix the MISSING lines first; the 'later' ones can wait for their step."; exit 1; fi
echo "Ready."
