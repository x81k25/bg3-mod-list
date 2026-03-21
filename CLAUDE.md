# *** THIS PROJECT RUNS ON WINDOWS — USE WINDOWS PATHS, POWERSHELL, AND GIT BASH ***

# BG3 Modded Co-Op — Automated Installation Guide

This file is designed to be executed by Claude Code. Run all steps in order. Each step should be completed and verified before moving to the next.

The goal: install a curated BG3 mod list (62 mods) for 4-player online co-op on Steam PC. All mod files and configuration are pre-built in this package. No downloads are needed — just file copies.

---

## Step 0: Locate BG3 Installation & AppData

### Find BG3 install directory

The game install contains `bin/bg3.exe`. Search in this order:

1. **Registry** (most reliable): `reg query "HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall\Steam App 1086940" /v InstallLocation`
2. **Steam library config**: Read `libraryfolders.vdf` — look for app ID `1086940`
   - Default Steam path: `C:\Program Files (x86)\Steam\config\libraryfolders.vdf`
   - Each library entry has a `"path"` — BG3 will be at `<path>\steamapps\common\Baldurs Gate 3\`
3. **Common locations** (fallback — check ALL of these, the install could be on any drive):
   - `C:\Program Files (x86)\Steam\steamapps\common\Baldurs Gate 3\`
   - `D:\SteamLibrary\steamapps\common\Baldurs Gate 3\`
   - `E:\SteamLibrary\steamapps\common\Baldurs Gate 3\`
   - Other drives with Steam libraries

Verify `bin/bg3.exe` exists in the found path. Store this path as `BG3_INSTALL`.

### Find BG3 AppData directory

This is where mods, saves, and profiles live. It is typically at:
- `%LOCALAPPDATA%\Larian Studios\Baldur's Gate 3\`

But verify it exists. Store this path as `BG3_APPDATA`.

Verify `BG3_APPDATA\PlayerProfiles\Public\` exists (the user must have launched BG3 at least once).
Create `BG3_APPDATA\Mods\` if it doesn't exist.

---

## Step 1: Clean Up Existing Mods

Before installing, remove any existing mods that might conflict.

1. **Back up existing modsettings.lsx**: Copy `BG3_APPDATA\PlayerProfiles\Public\modsettings.lsx` to `BG3_APPDATA\PlayerProfiles\Public\modsettings.lsx.backup` (if it exists)
2. **Back up existing Mods folder**: If `BG3_APPDATA\Mods\` contains any `.pak` files, move them all to `BG3_APPDATA\Mods\_old_mods\` so nothing is lost
3. **Remove old NativeMods**: If `BG3_INSTALL\bin\NativeMods\` exists and contains files, move them to `BG3_INSTALL\bin\NativeMods\_old\`
4. **Remove old Script Extender**: If `BG3_INSTALL\bin\DWrite.dll` exists, note that it will be overwritten in the next step (this is fine)

This ensures a clean slate. The user can restore from the backups if needed.

---

## Step 2: Install Script Extender

Copy from this package:

| Source | Destination |
|--------|------------|
| `tools/ScriptExtender/DWrite.dll` | `BG3_INSTALL/bin/DWrite.dll` |

Verify `DWrite.dll` is now next to `bg3.exe` in the `bin/` folder.

---

## Step 3: Install .pak Mods

Copy ALL `.pak` files from this package's `mods/` folder:

| Source | Destination |
|--------|------------|
| `mods/*.pak` (58 files) | `BG3_APPDATA/Mods/` |

Verify the count matches: 58 `.pak` files should now be in the Mods folder.

---

## Step 4: Install NativeMod DLLs

Create `BG3_INSTALL/bin/NativeMods/` if it doesn't exist. Copy:

| Source | Destination |
|--------|------------|
| `tools/NativeMods/BG3WASD.dll` | `BG3_INSTALL/bin/NativeMods/BG3WASD.dll` |
| `tools/NativeMods/BG3WASD.toml` | `BG3_INSTALL/bin/NativeMods/BG3WASD.toml` |
| `tools/NativeMods/BG3NativeCameraTweaks.dll` | `BG3_INSTALL/bin/NativeMods/BG3NativeCameraTweaks.dll` |
| `tools/NativeMods/BG3NativeCameraTweaks.toml` | `BG3_INSTALL/bin/NativeMods/BG3NativeCameraTweaks.toml` |

---

## Step 5: Install Loose File Mods

### Follow The Leader
Extract from the zip preserving folder structure to `BG3_INSTALL/Data/`:

| Source zip | Destination |
|-----------|------------|
| `mods/Over Time V2 With Vamp Scar-12589-*.zip` | `BG3_INSTALL/Data/` (preserving `Generated/` structure) |

### Party Limit Begone
Extract meta.lsx files to the game's Mods directories:

| Source zip | Destination |
|-----------|------------|
| `mods/Party Limit Begone Standalone v3.4-327-*.zip` | `BG3_INSTALL/` (preserving `Mods/` structure) |

**IMPORTANT:** After extracting, run `PartyLimitBegonePatcher.bat` (included in the zip) to patch bg3.exe for multiplayer support. This must be done by each player.

---

## Step 6: Install Load Order

Copy the pre-configured load order:

| Source | Destination |
|--------|------------|
| `export/modsettings.lsx` | `BG3_APPDATA/PlayerProfiles/Public/modsettings.lsx` |

This overwrites the existing file (which was backed up in Step 1).

**NOTE:** The modsettings.lsx must be regenerated if the mod list changes. Use BG3 Mod Manager to set load order, then export.

Two load order formats are available in `export/`:
- `modsettings.lsx` — the XML format BG3 reads directly. Copy to `BG3_APPDATA/PlayerProfiles/Public/`
- `load_order_corrected.json` — JSON format for importing into BG3 Mod Manager (File > Import Order from File). Use this to restore the correct load order in the mod manager, then Export to Game.

---

## Step 7: Verify Installation

Run these checks and report results to the user:

1. `DWrite.dll` exists in `BG3_INSTALL/bin/` (next to `bg3.exe`)
2. 58 `.pak` files exist in `BG3_APPDATA/Mods/`
3. 4 files exist in `BG3_INSTALL/bin/NativeMods/` (2 DLLs + 2 TOMLs)
4. `modsettings.lsx` exists in `BG3_APPDATA/PlayerProfiles/Public/`
5. Party Limit Begone meta.lsx files exist in `BG3_INSTALL/Mods/Gustav/`, `GustavDev/`, `GustavX/`, etc.
6. Follow The Leader loose files exist in `BG3_INSTALL/Data/Generated/`

If all checks pass, tell the user:
- Launch BG3 from Steam as normal
- Dismiss the "data mismatch" warning (this is expected)
- Go to Character Creation and look for Artificer, Blood Hunter, Mystic, Alchemist, and Psion classes
- If those classes appear, mods are working
- For multiplayer: all 4 players must have identical files from this package

---

## Notes

- **BG3 Mod Manager** (`tools/BG3ModManager/`) is included but NOT required for installation. It's only needed if the user wants to view or reorder the mod list later.
- The `scripts/` folder contains automation tools used to build this package. They are not needed for installation.
- See `README.md` for the full manual install guide and troubleshooting.
- See `bg3-modlist.md` for the complete mod list with descriptions and source links.
- See `docs/compatibility.md` for the full compatibility analysis.
- See `docs/candidate-mod-list.md` for the research that produced this mod list.

---

# Package Contents

```
bg3mm/
  README.md               # Human-readable install guide
  CLAUDE.md               # This file — Claude Code automation guide
  bg3-modlist.md           # Full mod list with descriptions and links
  docs/
    compatibility.md      # Compatibility analysis — conflicts, deps, Patch 8 status
    candidate-mod-list.md # Full research list with approval status
  export/
    modsettings.lsx       # Pre-configured load order
  mods/
    *.pak                 # 58 .pak mod files
  tools/
    ScriptExtender/
      DWrite.dll          # Norbyte's Script Extender
    NativeMods/
      BG3WASD.dll         # WASD Character Movement
      BG3WASD.toml
      BG3NativeCameraTweaks.dll
      BG3NativeCameraTweaks.toml
    BG3ModManager/        # Optional — LaughingLeader's mod manager GUI
  scripts/                # Build/automation tools (not needed for install)
  zip.ps1                 # PowerShell script to rebuild this package
```
