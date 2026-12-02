#!/bin/bash
set -euo pipefail
label="io.github.tft-locale-macos"
launchctl bootout "gui/$(id -u)/$label" 2>/dev/null || true
rm -f "$HOME/Library/LaunchAgents/$label.plist"
echo 'Automatic helper disabled. Backups retained. To restore the latest saved language after quitting Riot:'
echo 'python3 "$HOME/Library/Application Support/TFTLocaleMacOS/tft_locale.py" restore'
