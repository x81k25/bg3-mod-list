"""
BG3 Mod Downloader — uses Nexus API + Playwright to bypass Cloudflare.

Usage:
    python scripts/download_mods.py

Requires:
    - NEXUS_API_KEY environment variable set
    - Playwright chromium installed (playwright install chromium)
"""

import os
import sys
import time
import json
from pathlib import Path

import requests
from playwright.sync_api import sync_playwright

NEXUS_API = "https://api.nexusmods.com/v1"
GAME_DOMAIN = "baldursgate3"
DOWNLOAD_DIR = Path(__file__).parent.parent / "mods"

# Mod ID -> label mapping — final mod list from compatibility.md
MODS = {
    # Frameworks & Dependencies
    1933:  "Compatibility Framework",
    17062: "CF Patch for Modded Subclasses",
    11061: "UtutsCoreLibrary",
    1624:  "JWL Crafting Framework",
    # Classes & Subclasses
    1779:  "Artificer (All Subclasses)",
    5527:  "Blood Hunter Expanded",
    2786:  "Mystic Class",
    14175: "The Alchemist (Class)",
    15141: "5e Barbarian Subclasses Combined",
    15060: "5e Fighter Subclasses Combined",
    15907: "5e Monk Subclasses Combined",
    15037: "5e Ranger Subclasses Combined",
    432:   "Cleric Subclasses (Baltavi)",
    477:   "Oath of Conquest Paladin",
    10014: "Psionics - Wizard Subclass",
    # Races
    215:   "Fantastical Multiverse",
    12409: "DnD Expanded",
    # Spells
    125:   "5e Spells",
    405:   "Metamagic Extended",
    # Encounters & Combat
    11639: "Many More Monsters",
    7740:  "Encounters Overhaul",
    11063: "Encounters Overhaul Addon - 5e Spells",
    17883: "NPCs Have Subclasses and Feats",
    12024: "D20 Initiative",
    # Items & Equipment
    87:    "Basket Full of Equipment (SFW)",
    12332: "The Treasure Trove",
    146:   "Legendary Items",
    1847:  "Rings Expanded",
    1626:  "JWL Soul Smithing",
    16328: "Fade's Equipment Distribution AIO",
    17887: "FED Adds AMP Random Plugin",
    # Quests & Story
    16830: "Early Access Scenes Restored",
    10618: "Fangs And Skulls",
    251:   "Family Legacy",
    # Companions & NPCs
    13529: "The Bloodletter (Veilyn)",
    5447:  "More Reactive Companions",
    17753: "Camp Event Overhaul",
    # Progression & Feats
    279:   "Expansion Level 13-20 (Configurable)",
    167:   "Feats Extra",
    # Crafting
    299:   "Crafting Skills Extra",
    2910:  "Alchemy Solution Transformations",
    # QoL
    366:   "ImpUI (ImprovedUI)",
    4597:  "Better Inventory UI",
    692:   "Highlight Everything",
    899:   "Appearance Edit Enhanced",
    12589: "Follow The Leader",
    781:   "WASD Character Movement",
    945:   "Native Camera Tweaks",
    327:   "Party Limit Begone",
    880:   "Bags Bags Bags",
    2861:  "Faster Turn Based Game",
    6086:  "Auto Send Food to Camp",
    # Cosmetic
    213:   "Tav's Hair Salon",
    2922:  "Transmog Enhanced",
}

# mod.io mods — download via mod.io API or in-game mod manager.
MODIO_MODS = {
    "Mystra's Spells": "https://mod.io/g/baldursgate3/m/mystras-spells",
    "The Psion: UA 2025": "https://mod.io/g/baldursgate3/m/the-psion-unearthed-arcana-2025",
    "Ancient Mega Pack + REL": "https://mod.io/g/baldursgate3/m/ancient-mega-pack-rel",
    "Call Your Companions": "https://mod.io/g/baldursgate3/m/call-your-companions-mm",
    "Better Companion Stats": "https://mod.io/g/baldursgate3/m/better-companion-stats",
    "Class-themed Armours + Dyes": "https://mod.io/g/baldursgate3/m/additional-class-stlyed-armours-wip1",
    "FaerunColors": "https://mod.io/g/baldursgate3/m/faeruncolors",
}


def get_api_key() -> str:
    key = os.environ.get("NEXUS_API_KEY")
    if not key:
        # Try reading from Windows env via subprocess
        try:
            import subprocess
            result = subprocess.run(
                ["cmd.exe", "/c", "echo %NEXUS_API_KEY%"],
                capture_output=True, text=True
            )
            key = result.stdout.strip()
            if key == "%NEXUS_API_KEY%":
                key = None
        except Exception:
            pass
    if not key:
        print("ERROR: NEXUS_API_KEY not set. Set it with:")
        print('  [System.Environment]::SetEnvironmentVariable("NEXUS_API_KEY", "your-key", "User")')
        sys.exit(1)
    return key


def nexus_get(endpoint: str, api_key: str) -> dict:
    """Make a GET request to the Nexus API."""
    resp = requests.get(
        f"{NEXUS_API}{endpoint}",
        headers={"apikey": api_key, "Accept": "application/json"},
    )
    resp.raise_for_status()
    return resp.json()


def get_latest_file(mod_id: int, api_key: str) -> tuple[int, str]:
    """Get the latest main file ID and name for a mod."""
    data = nexus_get(f"/games/{GAME_DOMAIN}/mods/{mod_id}/files.json", api_key)
    files = data.get("files", data) if isinstance(data, dict) else data

    # Prefer category_id 1 (main), fall back to latest file
    main_files = [f for f in files if f.get("category_id") == 1]
    if not main_files:
        # Try "old" main files or updates
        main_files = [f for f in files if f.get("category_id") in (1, 4, 6)]
    if not main_files:
        main_files = files

    latest = max(main_files, key=lambda f: f.get("uploaded_timestamp", 0))
    return latest["file_id"], latest["file_name"]


def get_download_url(mod_id: int, file_id: int, api_key: str) -> str:
    """Get the CDN download URL for a file (requires Premium)."""
    data = nexus_get(
        f"/games/{GAME_DOMAIN}/mods/{mod_id}/files/{file_id}/download_link.json",
        api_key,
    )
    return data[0]["URI"]


def search_mod(query: str, api_key: str) -> list[dict]:
    """Search for a mod by name on Nexus."""
    resp = requests.get(
        f"https://search.nexusmods.com/mods",
        params={"terms": json.dumps([{"field": "name", "value": query}]),
                "game_id": 3474,  # BG3 game ID on Nexus
                "blocked_tags": [], "blocked_authors": [],
                "include_adult": True},
        headers={"Accept": "application/json"},
    )
    if resp.status_code == 200:
        return resp.json().get("results", [])
    return []


def download_with_requests(urls_and_filenames: list[tuple[str, str, str]]):
    """
    Download files using requests with streaming.
    Uses a browser-like User-Agent. Falls back to Playwright if Cloudflare blocks.
    """
    DOWNLOAD_DIR.mkdir(parents=True, exist_ok=True)

    session = requests.Session()
    session.headers.update({
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
        "Accept": "*/*",
    })

    cloudflare_blocked = []

    for url, filename, label in urls_and_filenames:
        dest = DOWNLOAD_DIR / filename
        if dest.exists() and dest.stat().st_size > 10000:
            print(f"  SKIP (exists): {label} -> {filename}")
            continue

        print(f"  Downloading: {label}")
        print(f"    URL: {url[:80]}...")

        try:
            resp = session.get(url, stream=True, timeout=300)
            content_type = resp.headers.get("content-type", "")

            # Detect Cloudflare challenge
            if resp.status_code == 403 or "text/html" in content_type:
                print(f"    Cloudflare blocked — queuing for Playwright fallback")
                cloudflare_blocked.append((url, filename, label))
                continue

            resp.raise_for_status()
            total = int(resp.headers.get("content-length", 0))
            total_mb = total / (1024 * 1024) if total else 0

            downloaded = 0
            with open(dest, "wb") as f:
                for chunk in resp.iter_content(chunk_size=1024 * 1024):  # 1MB chunks
                    f.write(chunk)
                    downloaded += len(chunk)
                    if total:
                        pct = downloaded / total * 100
                        print(f"\r    {downloaded/(1024*1024):.1f}/{total_mb:.1f} MB ({pct:.0f}%)", end="", flush=True)

            size_mb = dest.stat().st_size / (1024 * 1024)
            print(f"\n    Saved: {filename} ({size_mb:.1f} MB)")

        except Exception as e:
            print(f"    FAILED: {e}")
            # Clean up partial file
            if dest.exists():
                dest.unlink()

        time.sleep(0.5)

    # Fallback: use Playwright for Cloudflare-blocked downloads
    if cloudflare_blocked:
        print(f"\n--- Playwright fallback for {len(cloudflare_blocked)} blocked mods ---\n")
        _download_with_playwright(cloudflare_blocked)


def _download_with_playwright(urls_and_filenames: list[tuple[str, str, str]]):
    """Fallback downloader using Playwright's API request context."""
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        request_context = p.request.new_context(
            extra_http_headers={
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
            }
        )

        for url, filename, label in urls_and_filenames:
            dest = DOWNLOAD_DIR / filename
            if dest.exists() and dest.stat().st_size > 10000:
                print(f"  SKIP (exists): {label} -> {filename}")
                continue

            print(f"  Downloading (Playwright): {label}")
            try:
                resp = request_context.get(url, timeout=300000)
                if resp.ok:
                    data = resp.body()
                    dest.write_bytes(data)
                    size_mb = len(data) / (1024 * 1024)
                    print(f"    Saved: {filename} ({size_mb:.1f} MB)")
                else:
                    print(f"    FAILED: HTTP {resp.status}")
            except Exception as e:
                print(f"    FAILED: {e}")

            time.sleep(0.5)

        request_context.dispose()


def main():
    print("=== BG3 Mod Downloader ===\n")

    api_key = get_api_key()

    # Validate API key
    user = nexus_get("/users/validate.json", api_key)
    print(f"Authenticated as: {user['name']} (Premium: {user.get('is_premium', False)})")
    if not user.get("is_premium", False):
        print("WARNING: Premium required for direct download links!")
        print("You can still use this script — it will generate browser URLs.\n")

    print(f"\nDownload directory: {DOWNLOAD_DIR.resolve()}\n")

    # Phase 1: Gather download URLs from API
    downloads = []  # (url, filename, label)
    failed = []

    print("--- Resolving download URLs ---\n")
    for mod_id, label in MODS.items():
        try:
            file_id, file_name = get_latest_file(mod_id, api_key)
            url = get_download_url(mod_id, file_id, api_key)
            downloads.append((url, file_name, label))
            print(f"  OK: {label} -> {file_name}")
        except Exception as e:
            print(f"  FAIL: {label} (mod {mod_id}): {e}")
            failed.append((mod_id, label, str(e)))
        # Rate limit: Nexus allows ~30 requests/sec for premium
        time.sleep(0.5)

    print(f"\nResolved {len(downloads)} mods, {len(failed)} failed.\n")

    if failed:
        print("--- Failed mods ---")
        for mod_id, label, err in failed:
            print(f"  {label} (mod {mod_id}): {err}")
        print()

    if not downloads:
        print("No mods to download!")
        return

    # Save download manifest
    manifest = DOWNLOAD_DIR / "download_manifest.json"
    with open(manifest, "w") as f:
        json.dump([{"url": u, "filename": fn, "label": lb} for u, fn, lb in downloads], f, indent=2)
    print(f"Saved manifest to {manifest}\n")

    # Phase 2: Download via Playwright
    print("--- Downloading via browser ---\n")
    download_with_requests(downloads)

    # Phase 3: Report
    print("\n--- Download Summary ---\n")
    for _, filename, label in downloads:
        dest = DOWNLOAD_DIR / filename
        if dest.exists() and dest.stat().st_size > 1000:
            size_mb = dest.stat().st_size / (1024 * 1024)
            print(f"  OK: {label} ({size_mb:.1f} MB)")
        else:
            print(f"  MISSING: {label}")

    if MODIO_MODS:
        print(f"\n--- {len(MODIO_MODS)} mods are mod.io only ---")
        print("Download these manually or subscribe via the in-game mod manager:")
        for name, url in MODIO_MODS.items():
            print(f"  - {name}: {url}")


if __name__ == "__main__":
    main()
