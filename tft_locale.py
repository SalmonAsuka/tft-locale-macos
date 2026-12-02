#!/usr/bin/env python3
"""Unofficial macOS TFT locale helper. Only the live TFT metadata is edited."""
import argparse
import datetime
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import time

HOME = Path.home()
PRODUCT = Path("/Users/Shared/Riot Games/Metadata/teamfighttactics.live/teamfighttactics.live.product_settings.yaml")
APP = Path("/Applications/Teamfight Tactics.app")
STATE = HOME / "Library/Application Support/TFTLocaleMacOS"
BACKUPS = STATE / "backups"
TARGET = "zh_CN"
MAX_WRITES = 6
COOLDOWN = 5

def rewrite(data, target=TARGET):
    """Change only language fields; preserve the original line endings."""
    if not re.fullmatch(r"[a-z]{2}_[A-Z]{2}", target):
        raise ValueError("Invalid locale")
    s = data.decode("utf-8")
    m = re.search(r"(?m)^settings:\r?\n((?:[ \t]+[^\n]*\n?)+)", s)
    if not m:
        raise ValueError("Unknown Riot settings structure")
    block = m.group(1)
    if len(re.findall(r'(?m)^    region: "[^"]+"', block)) != 1:
        raise ValueError("Missing or ambiguous region")
    pattern = r'(?m)^    locale: "[a-z]{2}_[A-Z]{2}"'
    if len(re.findall(pattern, block)) != 1:
        raise ValueError("Missing or ambiguous locale")
    s = s[:m.start(1)] + re.sub(pattern, f'    locale: "{target}"', block) + s[m.end(1):]
    if target == "zh_CN":
        m = re.search(r'(?m)^    available_locales:\r?\n((?:    - "[a-z]{2}_[A-Z]{2}"\r?\n)+)', s)
        if not m:
            raise ValueError("Unknown available_locales structure")
        if '"zh_CN"' not in m.group(1):
            nl = "\r\n" if "\r\n" in s else "\n"
            s = s[:m.end(1)] + '    - "zh_CN"' + nl + s[m.end(1):]
    return s.encode("utf-8")

def processes():
    out = subprocess.run(["/bin/ps", "-axo", "pid=,comm="], check=True, capture_output=True, text=True).stdout
    rows = []
    for line in out.splitlines():
        parts = line.strip().split(None, 1)
        if len(parts) == 2:
            rows.append((parts[0], Path(parts[1]).name.lower()))
    return rows

def classify(rows):
    riot = sorted(pid for pid, name in rows if name == "riotclientservices")
    games = any(name.startswith(("tftclient", "tft-", "leagueclient", "teamfight tactics")) or name in ("tft", "leagueoflegends", "league of legends") for _, name in rows)
    return ",".join(riot), games

def atomic(path, data):
    fd, tmp = tempfile.mkstemp(prefix=".tft-locale-", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
        shutil.copymode(path, tmp)
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)

def backup(data):
    BACKUPS.mkdir(parents=True, exist_ok=True)
    p = BACKUPS / (datetime.datetime.now().strftime("%Y%m%d-%H%M%S-%f") + ".yaml")
    p.write_bytes(data)
    return p

def apply(require_launcher=False):
    session, game = classify(processes())
    if game or (require_launcher and not session):
        return False
    original = PRODUCT.read_bytes()
    desired = rewrite(original)
    if desired == original:
        return False
    session2, game = classify(processes())
    if game or (require_launcher and session2 != session) or PRODUCT.read_bytes() != original:
        return False
    p = backup(original)
    if PRODUCT.read_bytes() != original or classify(processes())[1]:
        return False
    atomic(PRODUCT, desired)
    print(f"{datetime.datetime.now().isoformat()} locale restored; backup: {p}", flush=True)
    return True

def tick():
    session, game = classify(processes())
    if not session or game or not PRODUCT.is_file():
        return
    STATE.mkdir(parents=True, exist_ok=True)
    path = STATE / "state.json"
    try:
        prev = json.loads(path.read_text())
    except (OSError, ValueError):
        prev = {}
    count = prev.get("count", 0) if prev.get("session") == session else 0
    if count >= MAX_WRITES:
        return
    if prev.get("session") == session and time.time() - prev.get("time", 0) < COOLDOWN:
        return
    if apply(require_launcher=True):
        path.write_text(json.dumps({"session": session, "count": count+1, "time": time.time()}))

def status():
    s = PRODUCT.read_text()
    for field in ("locale", "region"):
        m = re.search(rf'(?m)^    {field}: "([^"]+)"', s)
        print(f"{field}: {m.group(1) if m else 'unknown'}")
    paks = sorted((APP / "Contents/UE/TFT/Content/Paks").glob("pakchunk1-??_??-*.pak"))
    print("Language packs:", ", ".join(x.name for x in paks) or "not detected")
    log = HOME / "Library/Logs/TFT/TFT.log"
    if log.is_file():
        matches = re.findall(r"Overriding locale with command-line option \(([a-z]{2}_[A-Z]{2})\)", log.read_text(errors="replace"))
        if matches:
            print("Last game startup locale:", matches[-1])

def restore():
    if any(classify(processes())):
        raise RuntimeError("Quit Riot and games before restoring")
    files = sorted(BACKUPS.glob("*.yaml"))
    if not files:
        raise RuntimeError("No backups")
    original = PRODUCT.read_bytes()
    # Restore language fields only; never restore old server or patch settings.
    old = files[-1].read_bytes().decode()
    current = original.decode()
    pattern = r'(?m)^    locale: "[a-z]{2}_[A-Z]{2}"'
    m = re.search(pattern, old)
    if not m or len(re.findall(pattern, current)) != 1:
        raise RuntimeError("Unknown locale format")
    current = re.sub(pattern, lambda _: m.group(0), current)
    if '    - "zh_CN"' not in old:
        current = re.sub(r'(?m)^    - "zh_CN"\r?\n', '', current)
    atomic(PRODUCT, current.encode())
    print("Restored locale from", files[-1])

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("command", choices=["tick", "apply", "status", "restore"])
    args = p.parse_args()
    if args.command == "tick": tick()
    elif args.command == "apply":
        print("Updated" if apply(require_launcher=True) else "No update; open Riot first and leave TFT closed.")
    elif args.command == "status": status()
    else: restore()

if __name__ == "__main__":
    main()
