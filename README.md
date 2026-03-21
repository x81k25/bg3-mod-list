# BG3 Modded 4-Player Co-Op Setup

A curated list of 64 mods for a fully modded Baldur's Gate 3 online co-op playthrough (4 players on Steam PC). The focus is on new experiences: classes, encounters, companions, quests, loot, and spells — with quality-of-life improvements on top.

**All 4 players must install the exact same mods and versions.** Mod mismatches will cause multiplayer to fail or behave unpredictably.

---

## Prerequisites

- Baldur's Gate 3 (Patch 8+) installed via **Steam**
- Windows 10/11
- ~5 GB of free disk space for mod files
- All 4 players using this same package

---

## Key Paths

You need to know two paths on your system.

### BG3 Install Directory

Where the game is installed. This folder contains a `bin\` subfolder with `bg3.exe` inside it. Common locations:
- `C:\Program Files (x86)\Steam\steamapps\common\Baldurs Gate 3\`
- `D:\SteamLibrary\steamapps\common\Baldurs Gate 3\`
- `E:\SteamLibrary\steamapps\common\Baldurs Gate 3\`

**To find yours:** Open Steam, right-click BG3, Manage > Browse Local Files.

### BG3 AppData Directory

Where mods, saves, and profiles live:
- `%LOCALAPPDATA%\Larian Studios\Baldur's Gate 3\`
- Which usually resolves to: `C:\Users\<your-username>\AppData\Local\Larian Studios\Baldur's Gate 3\`

**To get there:** Press `Win+R`, type `%LOCALAPPDATA%\Larian Studios\Baldur's Gate 3` and press Enter.

Inside this folder you should see `PlayerProfiles\` and `Mods\`. If the `Mods\` subfolder does not exist, create it.

---

## Install Steps

This package contains everything you need. No mod manager, no Nexus account, no additional downloads required.

### Step 1: Copy Script Extender

Required by many mods. Copy:

| Source (in this package) | Destination |
|---|---|
| `tools/ScriptExtender/DWrite.dll` | `<BG3 Install>/bin/DWrite.dll` |

It must sit **next to `bg3.exe`** in the `bin\` folder.

### Step 2: Copy .pak Mods

Copy **all 58** `.pak` files from this package's `mods/` folder:

| Source (in this package) | Destination |
|---|---|
| Everything in `mods/*.pak` (58 files) | `%LOCALAPPDATA%\Larian Studios\Baldur's Gate 3\Mods\` |

Make sure the `Mods\` folder exists first.

### Step 3: Copy NativeMod DLLs

WASD Movement and Camera Tweaks are DLL-based mods. They do NOT go in the Mods folder.

| Source (in this package) | Destination |
|---|---|
| `tools/NativeMods/BG3WASD.dll` | `<BG3 Install>/bin/NativeMods/BG3WASD.dll` |
| `tools/NativeMods/BG3WASD.toml` | `<BG3 Install>/bin/NativeMods/BG3WASD.toml` |
| `tools/NativeMods/BG3NativeCameraTweaks.dll` | `<BG3 Install>/bin/NativeMods/BG3NativeCameraTweaks.dll` |
| `tools/NativeMods/BG3NativeCameraTweaks.toml` | `<BG3 Install>/bin/NativeMods/BG3NativeCameraTweaks.toml` |

Create the `NativeMods\` folder inside `bin\` if it doesn't exist.

### Step 4: Install Party Limit Begone

Extract the contents of `mods/Party Limit Begone Standalone v3.4-327-*.zip` to your `<BG3 Install>/` directory (preserving the `Mods/` folder structure inside the zip).

**Then run `PartyLimitBegonePatcher.bat`** to patch bg3.exe for multiplayer. Every player must do this.

### Step 5: Install Follow The Leader

Extract the contents of `mods/Over Time V2 With Vamp Scar-12589-*.zip` to `<BG3 Install>/Data/` (preserving the `Generated/` folder structure inside the zip).

### Step 6: Copy Load Order

Copy the pre-configured `modsettings.lsx`:

| Source (in this package) | Destination |
|---|---|
| `export/modsettings.lsx` | `%LOCALAPPDATA%\Larian Studios\Baldur's Gate 3\PlayerProfiles\Public\modsettings.lsx` |

This **overwrites** the existing `modsettings.lsx`. Back up the original if you have existing mods.

### Step 7: Launch and Verify

1. Launch BG3 from Steam as normal
2. Dismiss the **"data mismatch" warning** — this is expected
3. Go to **Character Creation**
4. Check for modded classes: **Artificer**, **Blood Hunter**, **Mystic**, **Alchemist**, **Psion**
5. If those classes appear, your mods are working

---

## What Goes Where — Summary

| What | Where | Notes |
|------|-------|-------|
| `DWrite.dll` | `<BG3 Install>/bin/` | Next to `bg3.exe` |
| All `mods/*.pak` files (58) | `<AppData>/Mods/` | Create folder if needed |
| `BG3WASD.dll`, `.toml` | `<BG3 Install>/bin/NativeMods/` | Create folder if needed |
| `BG3NativeCameraTweaks.dll`, `.toml` | `<BG3 Install>/bin/NativeMods/` | Create folder if needed |
| Party Limit Begone files | `<BG3 Install>/Mods/` | Run patcher after extracting |
| Follow The Leader files | `<BG3 Install>/Data/Generated/` | Loose files |
| `modsettings.lsx` | `<AppData>/PlayerProfiles/Public/` | Overwrites existing file |

**Load order files in `export/`:**
- `modsettings.lsx` — XML format, copy directly to `<AppData>/PlayerProfiles/Public/`
- `load_order_corrected.json` — JSON format, import into BG3 Mod Manager via File > Import Order from File, then Export to Game

Where:
- `<BG3 Install>` = your BG3 install directory (see Key Paths above)
- `<AppData>` = `%LOCALAPPDATA%\Larian Studios\Baldur's Gate 3\`

---

## Mod List Overview

64 mods across these categories:

| Category | Count | Highlights |
|----------|-------|-----------|
| Frameworks & Dependencies | 6 | Compatibility Framework, Script Extender, ImpUI |
| Classes & Subclasses | 12 | Artificer, Blood Hunter, Mystic, Alchemist, Psion, Rangers, Clerics, Paladins |
| Races | 2 | Fantastical Multiverse (54 races), DnD Expanded |
| Spells | 3 | 5e Spells, Mystra's Spells, Metamagic Extended |
| Encounters & Combat | 5 | Many More Monsters, Encounters Overhaul + Addon, NPCs w/ Subclasses, D20 Initiative |
| Items & Loot | 9 | Ancient Mega Pack, FED AIO, Legendary Items, Rings Expanded, Soul Smithing |
| Quests & Story | 3 | EA Scenes Restored, Fangs And Skulls, Family Legacy |
| Companions | 5 | Bloodletter, More Reactive Companions, Camp Event Overhaul |
| Progression & Feats | 2 | Expansion Level 13-20, Feats Extra |
| Crafting | 2 | Crafting Skills Extra, Alchemy Transformations |
| QoL & UI | 7 | Party Limit Begone, Bags Bags Bags, Faster TBG, Auto Food |
| Cosmetic | 3 | Tav's Hair Salon, FaerunColors, Transmog Enhanced |
| Non-pak installs | 3 | WASD Movement, Camera Tweaks, Follow The Leader |

See `bg3-modlist.md` for the complete list with links, descriptions, and load order.

---

## Multiplayer Notes

- **All 4 players must have identical mod files and versions.** Use this same package for everyone.
- All players are on **Steam PC** — this is the best-supported scenario.
- When joining a modded session, BG3 shows a **"data mismatch" warning** — **dismiss it**, this is normal.
- The host creates the lobby; other players join via Steam invite.
- **Party Limit Begone** requires each player to run `PartyLimitBegonePatcher.bat` on their own bg3.exe.
- Do NOT add or remove mods mid-playthrough without coordinating with all players.
- NativeMods (WASD, Camera) are client-side but keeping them identical is recommended.

---

## Known Issues

- Some encounter mods stacking may cause difficulty spikes with a full 4-player party. If fights feel overwhelming, consider removing NPCs Have Subclasses and Feats first.
- **Follow The Leader** (N:12589) has very low activity (16 endorsements) — may have issues on newer patches.
- A few mods have unconfirmed Patch 8 status — see `docs/compatibility.md` for the full list.

---

## Troubleshooting

| Issue | Fix |
|-------|-----|
| Modded classes don't appear in character creation | Verify all 58 `.pak` files are in the correct `Mods` folder and `modsettings.lsx` is in `PlayerProfiles\Public\` |
| "Mod mismatch" in co-op | All players must use the exact same files from this package |
| Game crashes on launch | Try removing `.pak` files one at a time to isolate the conflict. Start with newest mods. |
| Script Extender not loading | Verify `DWrite.dll` is in `bin/` next to `bg3.exe` |
| WASD/Camera mods not working | Verify Script Extender is installed and `bin\NativeMods\` contains the `.dll` files |
| Party Limit Begone not working in MP | Run `PartyLimitBegonePatcher.bat` on bg3.exe. All players must do this. |
| Cleric subclasses missing | Ensure Compatibility Framework and CF Patch for Modded Subclasses are both installed |

---

## Package Contents

```
bg3mm/
  README.md               # This file — human install guide
  CLAUDE.md               # Claude Code automation guide
  bg3-modlist.md           # Full mod list with descriptions, links, load order
  docs/
    compatibility.md      # Compatibility analysis — conflicts, deps, Patch 8 status
    candidate-mod-list.md # Research list with approval status
  export/
    modsettings.lsx       # Pre-configured load order
  mods/
    *.pak                 # 58 .pak mod files
  tools/
    ScriptExtender/       # Norbyte's Script Extender (DWrite.dll)
    NativeMods/           # WASD + Camera Tweaks DLLs
    BG3ModManager/        # Optional mod manager GUI
  scripts/                # Build/automation scripts
```

---

## Using Claude Code

If you have [Claude Code](https://claude.com/claude-code) installed, you can run the install semi-autonomously:

1. Extract this package
2. Open a terminal in the extracted directory
3. Run `claude` — it will read `CLAUDE.md` and follow the installation guide
4. It will locate your BG3 install, copy files to the right places, and verify the setup
