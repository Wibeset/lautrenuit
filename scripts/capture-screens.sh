#!/bin/sh
# Captures the row of screens from the iOS app in the simulator, with its sample dreams,
# and writes them as AVIF + WebP to assets/screens/<lang>/.
#
#   scripts/capture-screens.sh fr      # or: en, es
#
# Needs Xcode, ../lautrenuit-ios, and cwebp + avifenc (brew install webp libavif).
set -eu

LANG_CODE=${1:?usage: $0 fr|en|es}
case "$LANG_CODE" in
  fr) LOCALE=fr_CA ;;
  en) LOCALE=en_CA ;;
  es) LOCALE=es_MX ;;
  *) echo "unknown language: $LANG_CODE" >&2; exit 1 ;;
esac

SITE=$(cd "$(dirname "$0")/.." && pwd)
IOS=${IOS_REPO:-$SITE/../lautrenuit-ios}
# A simulator name or UDID; a UDID keeps the capture off a simulator you're using.
DEVICE=${DEVICE:-iPhone 17 Pro}
UDID_PATTERN='[0-9A-F]{8}(-[0-9A-F]{4}){3}-[0-9A-F]{12}'
if echo "$DEVICE" | grep -qxE "$UDID_PATTERN"; then
  UDID=$DEVICE
else
  # "Name (" so « iPhone 17 Pro » doesn't pick « iPhone 17 Pro Max ».
  UDID=$(xcrun simctl list devices available | grep -F "    $DEVICE (" | grep -m1 -oE "$UDID_PATTERN")
fi
BUNDLE=ca.wibeset.LautreNuit
OUT=$SITE/assets/screens/$LANG_CODE
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT

# Unsigned: the simulator doesn't need a team, and the sample dreams live in memory.
if [ -z "${SKIP_BUILD:-}" ]; then
  xcodebuild -project "$IOS/LautreNuit.xcodeproj" -scheme LautreNuit -configuration Debug \
    -destination "platform=iOS Simulator,id=$UDID" -derivedDataPath "$IOS/build" build -quiet CODE_SIGNING_ALLOWED=NO
fi
xcrun simctl boot "$UDID" 2>/dev/null || true
xcrun simctl bootstatus "$UDID" >/dev/null
xcrun simctl install "$UDID" "$IOS/build/Build/Products/Debug-iphonesimulator/LautreNuit.app"
xcrun simctl status_bar "$UDID" override --time 9:41 --dataNetwork wifi --wifiMode active \
  --wifiBars 3 --cellularMode active --cellularBars 4 --batteryState charged --batteryLevel 100
trap 'xcrun simctl status_bar "$UDID" clear; rm -rf "$TMP"' EXIT

# The dream dictated on the capture screen, as on the App Store screenshots.
dream_text() {
  case "$1" in
    fr) echo "J’étais dans la maison de grand-mère, mais il y avait un couloir de plus, et au bout une salle de concert vide." ;;
    en) echo "I was in Grandma’s house, but there was an extra hallway, and at the end of it an empty concert hall." ;;
    es) echo "Estaba en la casa de la abuela, pero había un pasillo de más, y al fondo una sala de conciertos vacía." ;;
  esac
}

mkdir -p "$OUT"
# Site name → app debug screen, the row of phones on the home page (the -debugScreen names are listed in
# lautrenuit-ios's LautreNuitApp.swift). SCREENS="nights:nights" recaptures only some.
SCREENS=${SCREENS:-"nights:nights capture:capture dream:dream elements:element sky:sky"}
# The site is on ink, so the app is captured dark (the capture screen is always black and dim red).
for pair in $SCREENS; do
  name=${pair%%:*} screen=${pair#*:}
  xcrun simctl terminate "$UDID" "$BUNDLE" 2>/dev/null || true
  # The capture screen listens to a dream, dictated without a microphone.
  if [ "$screen" = capture ]; then set -- -fakeDictation "$(dream_text "$LANG_CODE")"; else set --; fi
  xcrun simctl launch "$UDID" "$BUNDLE" -seedSampleData -inMemoryStore -sampleHealth -skipLock -appearance dark \
    -AppleLanguages "($LANG_CODE)" -AppleLocale "$LOCALE" -debugScreen "$screen" "$@" >/dev/null
  sleep 6
  xcrun simctl io "$UDID" screenshot "$TMP/raw.png" >/dev/null 2>&1
  # 750 px wide covers the phone frame at 2x.
  sips -s format png --resampleWidth 750 "$TMP/raw.png" --out "$TMP/shot.png" >/dev/null
  cwebp -quiet -q 80 -m 6 -sharp_yuv "$TMP/shot.png" -o "$OUT/$name.webp"
  avifenc -q 60 -s 4 "$TMP/shot.png" "$OUT/$name.avif" >/dev/null
  echo "$OUT/$name"
done
xcrun simctl terminate "$UDID" "$BUNDLE" 2>/dev/null || true
