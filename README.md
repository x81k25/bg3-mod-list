# BG3 modded multiplayer setup

a guide for setting up a modded 4-player online co-op Baldur's Gate 3 playthrough.

## overview

this project manages a curated mod list for BG3 (Patch 8+) focused on **new content** — encounters, classes, companions, quests — for 4-player co-op. all players must run identical mod lists.

## files

| file | purpose |
|------|---------|
| `bg3-modlist.md` | the curated mod list with categories, links, and compatibility notes |
| `README.md` | this guide — human-readable installation walkthrough |
| `CLAUDE.md` | AI assistant instructions — Claude Code can run the install autonomously |
| `tools/BG3ModManager/` | bundled mod manager (pre-downloaded) |
| `tools/ScriptExtender.zip` | bundled Script Extender (pre-downloaded) |
| `export/` | exported mod list + archive for sharing with co-op players |

## prerequisites

- Baldur's Gate 3 (Patch 8+) installed via Steam or GOG
- Windows 10/11
- all 4 players following this same guide

## key paths

you'll need to know two paths on your system:

### BG3 install directory
where the game is installed. contains `bin/bg3.exe`. common locations:
- **Steam (default):** `C:\Program Files (x86)\Steam\steamapps\common\Baldurs Gate 3\`
- **Steam (custom library):** `D:\SteamLibrary\steamapps\common\Baldurs Gate 3\` (or other drive)
- **GOG:** `C:\Program Files (x86)\GOG Galaxy\Games\Baldurs Gate 3\`

to find yours: open Steam → right-click BG3 → Manage → Browse Local Files

### BG3 AppData directory
where mods, saves, and profiles live. always at:
- `%LOCALAPPDATA%\Larian Studios\Baldur's Gate 3\`
- (usually `C:\Users\<you>\AppData\Local\Larian Studios\Baldur's Gate 3\`)

the `Mods\` subfolder is where all `.pak` mod files go.

## step 1: install the mod manager

we use **LaughingLeader's BG3 Mod Manager** for load order control and easy sharing.

if using this repo, the mod manager is pre-downloaded in `tools/BG3ModManager/`. otherwise:

1. go to [BG3 Mod Manager releases](https://github.com/LaughingLeader/BG3ModManager/releases)
2. download the latest `BG3ModManager_Latest.zip`
3. extract to a permanent location
4. run `BG3ModManager.exe`
5. on first launch, it should auto-detect your BG3 install. if not:
   - set **Game Data Path** to `<BG3 install>/Data`
   - set **Game Executable Path** to `<BG3 install>/bin/bg3.exe`
6. confirm the **Mods folder** is detected at `<AppData>/Mods`

## step 2: install Script Extender (required dependency)

several mods (5e Spells, class mods, etc.) require Norbyte's Script Extender.

if using this repo, a copy is at `tools/ScriptExtender.zip`. otherwise:

1. go to [Script Extender releases](https://github.com/Norbyte/bg3se/releases)
2. download the latest `.zip` (named like `BG3SE-Updater-YYYYMMDD.zip`)
3. extract `DWrite.dll` into your BG3 `bin/` folder (same folder as `bg3.exe`)
4. the Script Extender loads and auto-updates when you launch BG3

## step 3: download mods

download all mods from Nexus Mods. see `bg3-modlist.md` for the full list with links.

for each mod:
1. download the `.pak` file from Nexus Mods
2. place it in `<AppData>/Mods/`
3. the mod manager will detect it on next refresh

**tip:** create a Nexus Mods account for faster downloads. Premium allows direct download links.

## step 4: configure load order

1. open BG3 Mod Manager
2. all downloaded mods should appear in the left "inactive" panel
3. drag mods from inactive to active (right panel)
4. arrange load order per the `order` column in `bg3-modlist.md`
5. click **Export Order** to save

## step 5: export & share with co-op players

this is the critical step for multiplayer.

### host:
1. in BG3 Mod Manager: **File → Export Load Order to File** → save as `modlist.json`
2. **File → Export Load Order to Archive (ZIP)** → creates a `.zip` with all `.pak` files + load order
3. share the ZIP with your co-op partners (Google Drive, Discord, etc.)

### other players:
1. install BG3 Mod Manager (step 1)
2. install Script Extender (step 2)
3. extract all `.pak` files from the shared ZIP into your `<AppData>/Mods/` folder
4. in BG3 Mod Manager: **File → Import Load Order from File** → select the shared `modlist.json`
5. verify all mods show as active in the correct order

## step 6: test

1. launch BG3 through Steam/GOG as normal (Script Extender hooks in automatically)
2. verify mods are loaded on the main menu (check for new classes in character creation, etc.)
3. start a multiplayer lobby
4. have one other player join to verify mod sync works
5. if a player gets kicked or sees "mod mismatch" — compare mod lists and versions

## troubleshooting

| issue | fix |
|-------|-----|
| mod not showing up | verify `.pak` is in the correct `Mods` folder and is activated in the mod manager |
| "mod mismatch" in co-op | all players must have identical mod files and load order — re-export and re-import |
| game crashes on launch | disable mods one-by-one to find the conflict; check Patch 8 compatibility tag on Nexus |
| Script Extender not loading | verify `DWrite.dll` is in the `bin/` folder next to `bg3.exe` |
| mod manager can't find game | manually set Game Data Path and Game Executable Path in mod manager settings |

## using Claude Code

if you have [Claude Code](https://claude.com/claude-code) installed, you can run the install semi-autonomously:

1. clone this repo
2. open a terminal in the repo directory
3. run `claude` — it will read `CLAUDE.md` and follow the installation guide
4. it will locate your BG3 install, set up the mod manager and Script Extender, and guide you through mod downloads
