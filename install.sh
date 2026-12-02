#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
python="$(command -v python3)" || { echo 'Python 3 required'; exit 1; }
"$python" -c 'import sys; assert sys.version_info >= (3, 9)'
data="$HOME/Library/Application Support/TFTLocaleMacOS"
label="io.github.tft-locale-macos"
plist="$HOME/Library/LaunchAgents/$label.plist"
domain="gui/$(id -u)"
mkdir -p "$data" "$(dirname "$plist")"
launchctl bootout "$domain/$label" 2>/dev/null || true
cp tft_locale.py "$data/tft_locale.py"
"$python" - "$python" "$data" "$plist" "$label" <<'PY'
import pathlib, plistlib, sys
python, data, plist, label = sys.argv[1:]
p = pathlib.Path(data)
config = dict(Label=label, ProgramArguments=[python,str(p/'tft_locale.py'),'tick'], RunAtLoad=True,StartInterval=3,ThrottleInterval=3,StandardOutPath=str(p/'auto.log'),StandardErrorPath=str(p/'auto.log'))
pathlib.Path(plist).write_bytes(plistlib.dumps(config))
PY
launchctl bootstrap "$domain" "$plist"
echo "Installed. Open Riot Client, wait 10 seconds, then start TFT."
