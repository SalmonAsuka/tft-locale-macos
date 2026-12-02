# TFT Locale for macOS

[中文说明](README.zh-CN.md)

An unofficial locale helper for the **standalone Teamfight Tactics client on macOS**. It attempts to enable mainland Simplified Chinese (zh_CN) while preserving the existing region.

## Why this exists

The standalone TFT launcher can resolve an unsupported zh_CN setting to en_US when Riot Client starts. The workaround discovered through live testing is to update TFT's local product metadata after Riot Client opens but before TFT starts. The helper automates that timing.

## Requirements

- macOS with the standalone TFT client installed.
- Python 3.9+ (including a working Python installation available in Terminal).
- Tested workaround: Apple Silicon Mac, EUW, December 2026. Other regions and future game versions are unverified. This cleaned-up release has not yet been installed and tested in a live match.

## Install

Download or clone this repository, open Terminal in its directory, and run:

```sh
bash install.sh
```

Open Riot Client, wait about 10 seconds, then click Play. The first successful launch may download the language pack.

No administrator rights or third-party Python dependencies are required. Stop other locale helpers that modify the same TFT file before installing this version.

## Diagnostics

```sh
python3 "$HOME/Library/Application Support/TFTLocaleMacOS/tft_locale.py" status
```

The log and timestamped backups are under `~/Library/Application Support/TFTLocaleMacOS/`.

## Uninstall and rollback

```sh
bash uninstall.sh
```

To restore the latest backed-up language settings, quit Riot and all its games first, then run:

```sh
python3 "$HOME/Library/Application Support/TFTLocaleMacOS/tft_locale.py" restore
```

The rollback restores language fields only, without reverting server or patch settings. Backups and diagnostic logs are deliberately retained.

## Scope and limitations

- Only `teamfighttactics.live.product_settings.yaml` is edited.
- No game executable, assets, anti-cheat components, League of Legends or PBE settings, and no region fields are modified.
- The launch agent checks every 3 seconds; it skips running games and limits repeated writes to six per Riot Client process session.
- The local metadata can still be reset by Riot. The language pack is supplied by Riot, not this project.
- This is an experimental, unofficial community tool, not endorsed by Riot Games. Future patches may break it; use at your discretion.

## Acknowledgements

Inspired by community locale tools, including [riot-locale](https://github.com/LindseyZ1205/riot-locale) and [LOLauncher](https://github.com/ChenglongMa/LOLauncher). This implementation is standalone and does not bundle either project.

MIT License.
