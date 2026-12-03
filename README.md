# TFT Locale for macOS

[中文说明](README.zh-CN.md)

An unofficial locale helper for the **standalone Teamfight Tactics client on macOS**. It attempts to enable mainland Simplified Chinese (zh_CN) while preserving the existing region.

## Why this exists

This project started with a small observation while playing TFT on a Mac. Opening the standalone TFT application does not immediately start the game: it opens Riot Client first, and you then click Play to launch TFT.

I noticed that Riot Client resets the Chinese locale to its regional default during that first launch. Changing the language before opening the application therefore did not work. However, changing it after Riot Client had opened, but before clicking Play, worked on my EUW client.

The tool automates this timing. It waits for Riot Client to be running, then restores zh_CN in the standalone TFT local product metadata before TFT starts. It does not prevent every possible reset or modify the game while it is running.

## Download the macOS App (recommended)

**[Download from GitHub Releases](https://github.com/SalmonAsuka/tft-locale-macos/releases)**

Requires Apple Silicon (M-series) and macOS 13 or later. The native app does not require Python, riot-locale, Homebrew or Xcode at runtime.

### First-time setup

1. Download the latest macOS arm64 ZIP from Releases.
2. Extract it and drag `TFT Locale.app` into Applications.
3. Try opening TFT Locale. If macOS blocks the app, first verify that it came from this project's GitHub Releases and has not been tampered with. Then go to System Settings → Privacy & Security → Security, choose Open Anyway for TFT Locale, and follow the system prompt. Do not disable system-wide protections. [Apple guidance](https://support.apple.com/en-us/102445).
4. Open the app and click Enable (启用) to install the per-user background helper. No admin privileges are needed.
5. If an older TFT-only helper is detected, choose Migration (迁移旧版) and confirm. Uninstall riot-locale separately to avoid conflicts.
6. Click Launch TFT (启动云顶之弈), or open the standalone TFT app normally.

### Game installation location

Starting with v0.2.2, the app reads Riot's recorded installation path first, then checks macOS application registration and the standard system and user Applications directories. Custom locations, including mounted external drives, are supported when Riot or macOS recognizes the installation.

From v0.2.3, if detection fails, choose Game Location (游戏位置…) in the app. Paste the full .app path (e.g. `/Applications/Teamfight Tactics.app` or `/Volumes/Games/Teamfight Tactics.app`) or use Browse (浏览…). In Finder, locate the application, hold Option and right-click to copy its pathname. The app validates the TFT bundle and lets you revert to automatic detection. This preference does not modify Riot's installation directory.

### Live status

- **客户端已打开，请等待语言更改。** — Riot Client is open; wait for the language configuration to change.
- **客户端已打开，语言已更改完成，请点击游玩开始游戏。** — the helper has verified that the local live TFT configuration has settled on zh_CN; click Play in Riot Client.
- An update on the first launch may download the Chinese language pack. Verify the actual in-game language.

Closing the app does not stop the background helper; choose Disable (停用) to stop it. The new build has been compiled and configuration transformation self-tests passed. Future patches may affect compatibility.

The app is ad-hoc signed and not Apple notarized. macOS may show an unidentified-developer warning.

## Script version (optional)

The instructions below are for the original Python script. Native app users can skip them.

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


## Disclaimer

This is a free, open-source, non-commercial third-party community tool, not affiliated with, endorsed or sponsored by Riot Games or Tencent. It changes only local language settings; it does not provide cheats, modify game binaries, anti-cheat systems or server settings, or distribute game assets. Game names and trademarks belong to their respective owners. Software is provided as is; compatibility is not guaranteed. Users should understand the applicable terms and associated risks. Rights holders may contact the developer through GitHub.
