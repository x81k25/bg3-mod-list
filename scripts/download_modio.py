"""
BG3 mod.io Downloader — downloads mods from mod.io that aren't on Nexus.

Usage:
    python scripts/download_modio.py

Requires:
    - MODIO_API_KEY environment variable set
    - Get one free at https://mod.io/me/access
"""

import os
import sys
import time
import json
from pathlib import Path

import requests

MODIO_API = "https://g-6715.modapi.io/v1"
BG3_GAME_ID = 6715  # BG3 on mod.io
DOWNLOAD_DIR = Path(__file__).parent.parent / "mods"

# mod.io mods to download — name_id (URL slug) -> label
MODS = {
    "mystras-spells": "Mystra's Spells",
    "the-psion-unearthed-arcana-2025": "The Psion: UA 2025",
    "ancient-mega-pack-rel": "Ancient Mega Pack + REL",
    "call-your-companions-mm": "Call Your Companions",
    "better-companion-stats": "Better Companion Stats",
    "additional-class-stlyed-armours-wip1": "Class-themed Armours + Dyes",
    "faeruncolors": "FaerunColors",
}


def get_api_key() -> str:
    key = os.environ.get("MODIO_API_KEY")
    if not key:
        try:
            import subprocess
            result = subprocess.run(
                ["cmd.exe", "/c", "echo %MODIO_API_KEY%"],
                capture_output=True, text=True
            )
            key = result.stdout.strip()
            if key == "%MODIO_API_KEY%":
                key = None
        except Exception:
            pass
    if not key:
        print("ERROR: MODIO_API_KEY not set. Get one free at https://mod.io/me/access")
        print('Then set it:')
        print('  [System.Environment]::SetEnvironmentVariable("MODIO_API_KEY", "your-key", "User")')
        sys.exit(1)
    return key


def modio_get(endpoint: str, api_key: str, params: dict = None) -> dict:
    """Make a GET request to the mod.io API."""
    if params is None:
        params = {}
    params["api_key"] = api_key
    resp = requests.get(f"{MODIO_API}{endpoint}", params=params)
    resp.raise_for_status()
    return resp.json()


def find_game_id(api_key: str) -> int:
    """Return the BG3 game ID on mod.io (game-specific domain already scoped)."""
    return BG3_GAME_ID


def find_mod(game_id: int, name_id: str, api_key: str) -> dict | None:
    """Find a mod by its name_id (URL slug)."""
    data = modio_get(f"/games/{game_id}/mods", api_key, {"name_id": name_id})
    mods = data.get("data", [])
    if mods:
        return mods[0]
    return None


def download_mod_file(url: str, dest: Path):
    """Stream download a file."""
    resp = requests.get(url, stream=True, timeout=300)
    resp.raise_for_status()
    total = int(resp.headers.get("content-length", 0))
    total_mb = total / (1024 * 1024) if total else 0

    downloaded = 0
    with open(dest, "wb") as f:
        for chunk in resp.iter_content(chunk_size=1024 * 1024):
            f.write(chunk)
            downloaded += len(chunk)
            if total:
                pct = downloaded / total * 100
                print(f"\r    {downloaded/(1024*1024):.1f}/{total_mb:.1f} MB ({pct:.0f}%)", end="", flush=True)

    print()  # newline after progress


def main():
    print("=== BG3 mod.io Downloader ===\n")

    api_key = get_api_key()
    DOWNLOAD_DIR.mkdir(parents=True, exist_ok=True)

    # Find BG3 game ID
    print("Finding BG3 on mod.io...")
    game_id = find_game_id(api_key)
    print(f"  Using game_id: {game_id}\n")

    print("--- Downloading mods ---\n")

    for name_id, label in MODS.items():
        print(f"  Looking up: {label} ({name_id})")

        mod = find_mod(game_id, name_id, api_key)
        if not mod:
            print(f"    NOT FOUND on mod.io")
            continue

        mod_name = mod.get("name", name_id)
        modfile = mod.get("modfile")
        if not modfile:
            print(f"    No files available for {mod_name}")
            continue

        download_info = modfile.get("download", {})
        dl_url = download_info.get("binary_url")
        filename = modfile.get("filename", f"{name_id}.zip")

        if not dl_url:
            print(f"    No download URL for {mod_name}")
            continue

        dest = DOWNLOAD_DIR / filename
        if dest.exists() and dest.stat().st_size > 10000:
            size_mb = dest.stat().st_size / (1024 * 1024)
            print(f"    SKIP (exists): {filename} ({size_mb:.1f} MB)")
            continue

        print(f"    File: {filename}")
        print(f"    Version: {modfile.get('version', 'unknown')}")
        print(f"    Downloading...")

        try:
            download_mod_file(dl_url, dest)
            size_mb = dest.stat().st_size / (1024 * 1024)
            print(f"    Saved: {filename} ({size_mb:.1f} MB)")
        except Exception as e:
            print(f"    FAILED: {e}")
            if dest.exists():
                dest.unlink()

        time.sleep(0.5)

    # Summary
    print("\n--- Summary ---\n")
    for name_id, label in MODS.items():
        files = list(DOWNLOAD_DIR.glob(f"*{name_id}*")) + list(DOWNLOAD_DIR.glob(f"*mystra*"))
        if files:
            for f in files:
                size_mb = f.stat().st_size / (1024 * 1024)
                print(f"  OK: {label} -> {f.name} ({size_mb:.1f} MB)")
        else:
            print(f"  MISSING: {label}")


if __name__ == "__main__":
    main()
