# TFT Locale for macOS

[中文说明](README.zh-CN.md)

An unofficial locale helper for the **standalone Teamfight Tactics client on macOS**. It attempts to enable mainland Simplified Chinese (zh_CN) while preserving the existing region.

## Why this exists

This project started with a small observation while playing TFT on a Mac. Opening the standalone TFT application does not immediately start the game: it opens Riot Client first, and you then click Play to launch TFT.

I noticed that Riot Client resets the Chinese locale to its regional default during that first launch. Changing the language before opening the application therefore did not work. However, changing it after Riot Client had opened, but before clicking Play, worked on my EUW client.

The tool automates this timing. It waits for Riot Client to be running, then restores zh_CN in the standalone TFT local product metadata before TFT starts. It does not prevent every possible reset or modify the game while it is running.

## Requirements

- macOS with the standalone TFT client installed.
- Python 3.9+ (including a working Python installation available in Terminal).
- Tested workaround: Apple Silicon Mac, EUW, December 2026. Other regions and future game versions are unverified. This cleaned-up release has not yet been installed and tested in a live match.

## Install

Download or clone this repository, open Terminal in its directory, and run:

```sh
bash install.sh
```

### Everyday use

1. Open the standalone **Teamfight Tactics** application normally on macOS.
2. Riot Client will open automatically. Wait a few seconds (about 10 seconds is recommended for the background helper).
3. Click **Play**.
4. If an update appears on the first successful switch, it is a good indication that Riot may be downloading the Chinese language pack. Let the update finish.
5. Verify that TFT displays mainland Simplified Chinese. An update alone is not proof of success, and subsequent launches may not require an update.

You do not need to run the helper manually before each game.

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
