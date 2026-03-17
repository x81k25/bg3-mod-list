# *** THIS PROJECT RUNS ON WINDOWS — USE WINDOWS PATHS, POWERSHELL, AND GIT BASH ***

# instructions-of-the-day

- this is an empty project
- our goal today is to create a Baldur's Gate 3 mod list
- we want to play bg3 modded with 4 players via on-line co-op
  - this is a critical constrataint and should inform all decisions below
- we are playing the latest version of the game and we want to make sure that we play with mods that are compatible 
- our goal here is to increase the number of new experiences within the game, so we want to focus on:
  - mods that add new encounters
  - mods that add new characters to interact with
  - any mods that add new companions
  - mods that add new classes and thus a different way to play to the game
  - any mods that add new locations or quests
  - although not our primary goal, if there are universally recommended QoL mods, or mods that add items, this is okay too
  - we want to focus on mods that are generally lore friendly, but our limit here is not super srict
- the first goal will be to assess locations where we should look to gather mods that meet this criteria
- go ahead and built the modlist as an .md document
- use a .md table with relevant information
- then we will build a list of mods 
- we will then curate the mod list together
- then we need to find the best mod manager that plays our selected list of mods
  - this may involve some compromises; there may be some mods that are incompatible with some managers; we will cross this bridge when we get to it
- then once we have all mods and the manager selected we will install
- once the manager is installed, we will install all mods 
- we will test mods 
- we will create documentation and perhaps other outputs to allow the other 3 co-op players to sync mod lists

---

# installation-guide

Execute these steps in order. Check off each step as completed in short-term-memory below.

## Step 1: Locate BG3 Installation & AppData

### Find BG3 install directory
The game install contains `bg3.exe`. Search in this order:
1. **Registry** (most reliable): `reg query "HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall\Steam App 1086940" /v InstallLocation`
2. **Steam library config**: Read `libraryfolders.vdf` — look for app ID `1086940`
   - Default Steam path: `C:\Program Files (x86)\Steam\config\libraryfolders.vdf`
   - Each library entry has a `"path"` — BG3 will be at `<path>\steamapps\common\Baldurs Gate 3\`
3. **Common locations** (fallback):
   - `C:\Program Files (x86)\Steam\steamapps\common\Baldurs Gate 3\`
   - `D:\SteamLibrary\steamapps\common\Baldurs Gate 3\`
   - `E:\SteamLibrary\steamapps\common\Baldurs Gate 3\`
4. **GOG installs**: Check `C:\Program Files (x86)\GOG Galaxy\Games\Baldurs Gate 3\` or GOG registry entries

The `bin/` subfolder contains `bg3.exe` — this is where `DWrite.dll` (Script Extender) must go.

### Find BG3 AppData directory
This is where mods, saves, and profiles live. Always at:
- **Windows:** `%LOCALAPPDATA%\Larian Studios\Baldur's Gate 3\`
- Mods go in the `Mods\` subfolder

Verify this folder exists and contains `PlayerProfiles\` and `Mods\`. If `Mods\` doesn't exist, create it.

## Step 2: Install LaughingLeader's BG3 Mod Manager
- Check if `tools/BG3ModManager/BG3ModManager.exe` already exists in this repo (bundled)
- If not, download latest release: `curl -sL "https://github.com/LaughingLeader/BG3ModManager/releases/latest/download/BG3ModManager_Latest.zip"`
- Extract to `<this-repo>/tools/BG3ModManager/`
- Verify `BG3ModManager.exe` exists after extraction
- On first run, it should auto-detect paths. If not, configure:
  - Game Data Path → `<BG3 install>/Data`
  - Game Executable Path → `<BG3 install>/bin/bg3.exe`

## Step 3: Install Norbyte's Script Extender
- Check if `tools/ScriptExtender.zip` already exists in this repo (bundled)
- If not, find the latest release URL from https://github.com/Norbyte/bg3se/releases (the asset filename changes per release, e.g. `BG3SE-Updater-YYYYMMDD.zip`)
- Extract `DWrite.dll` from the zip into `<BG3 install>/bin/` (next to `bg3.exe`)
- This is a dependency for multiple mods (5e Spells, class mods, etc.)
- The Script Extender auto-updates itself on game launch, so an older updater zip is fine

## Step 4: Download All Mods
- Download each `.pak` file from Nexus Mods (see bg3-modlist.md for links)
- Place all `.pak` files in `<AppData>/Mods/`
- Note: Nexus downloads require browser interaction — this is a manual step for the user
- Track which mods are downloaded vs. pending

### Mod download checklist (from bg3-modlist.md):
**Encounters:**
- [ ] Many More Monsters
- [ ] Extra Encounters and Minibosses
- [ ] Additional Enemies - More Encounters and Fights
- [ ] Encounters Overhaul
- [ ] Tactician Enhanced

**Classes & Subclasses:**
- [ ] Artificer (All Subclasses)
- [ ] Blood Hunter Expanded
- [ ] Mystic Class
- [ ] 5e Barbarian Subclasses Combined
- [ ] 5e Fighter Subclasses Combined
- [ ] 5e Monk Subclasses Combined
- [ ] 5e Spells
- [ ] Fantastical Multiverse
- [ ] DnD Expanded

**Companions & NPCs:**
- [ ] The Bloodletter (Veilyn)
- [ ] Full Custom Companions (Hirelings)
- [ ] Early Access Scenes Restored

**Spells & Items:**
- [ ] Mystra Spells
- [ ] The Treasure Trove
- [ ] Fade's Equipment
- [ ] Basket Full of Equipment

**Quality of Life:**
- [ ] ImpUI (ImprovedUI)
- [ ] Teleport Party To You
- [ ] Follow The Leader
- [ ] WASD Character Movement
- [ ] Better Inventory UI
- [ ] ContainersExtended
- [ ] Highlight Everything
- [ ] Native Camera Tweaks
- [ ] Appearance Edit
- [ ] D20 Initiative

**Progression:**
- [ ] UnlockLevelCurve (Level 13-20)

## Step 5: Configure Load Order in Mod Manager
- Open BG3 Mod Manager
- Move all mods from Inactive to Active
- Set load order:
  1. Frameworks (Script Extender, ImpUI)
  2. Class/race mods (Artificer, Blood Hunter, subclass compilations, Fantastical Multiverse, DnD Expanded)
  3. Spell mods (5e Spells, Mystra Spells)
  4. Content mods (encounters, companions, items, restored content)
  5. QoL mods (Teleport, Follow The Leader, WASD, inventory, camera, etc.)
  6. Progression (UnlockLevelCurve)
- Save the load order

## Step 6: Export for Co-Op Players
- Export load order to JSON (`modlist.json`) — save in `<this-repo>/export/`
- Export load order to ZIP archive (includes all .pak files + order) — save in `<this-repo>/export/`
- This ZIP is what the other 3 players will use to sync

## Step 7: Test
- Launch BG3 through Steam/GOG as normal (Script Extender hooks in automatically)
- Verify mods are loaded on the main menu (check for new classes in character creation, etc.)
- Start a multiplayer lobby
- Have a co-op partner join with the same mod list
- Verify no mod mismatch errors
- Do a quick smoke test (create characters with modded classes, enter gameplay, check for encounters)

## Step 8: Create Player Sync Documentation
- Write a simplified guide for the other 3 players (what to download, where to extract, how to import)
- Include the exported ZIP and JSON in a shareable location
- Document any gotchas discovered during testing

---

# short-term-memory

## decisions
- Mod manager: LaughingLeader's BG3 Mod Manager (confirmed)
- Mod list: bg3-modlist.md (draft complete, pending curation)
- BG3 install path: D:\SteamLibrary\steamapps\common\Baldurs Gate 3 (found via registry)
- BG3 bin path: D:\SteamLibrary\steamapps\common\Baldurs Gate 3\bin\
- Nexus API key: stored in env var NEXUS_API_KEY (user is Premium)
- mod.io API key: stored in env var MODIO_API_KEY
- mod.io deprecated api.mod.io — need game-specific modapi.io domain (TODO: fix download_modio.py)

## progress
- [x] Step 0: Build mod list (bg3-modlist.md)
- [x] Step 1: Locate BG3 installation (D:\SteamLibrary\steamapps\common\Baldurs Gate 3)
- [x] Step 2: Install mod manager (downloaded + extracted to tools/BG3ModManager/)
- [x] Step 3: Install Script Extender (DWrite.dll placed in bin/, copy in tools/ScriptExtender.zip)
- [x] Step 4a: Download Nexus mods — 30/31 downloaded (2.0 GB in mods/)
  - FAILED: Teleport Party To You (mod 6956) — 403, mod may be hidden/removed. Need replacement.
  - scripts/download_mods.py — automated Nexus downloader (working, uses streaming requests)
- [ ] Step 4b: Download mod.io mods — Mystra's Spells pending
  - scripts/download_modio.py — needs fix: mod.io deprecated api.mod.io, must use modapi.io domain
- [ ] Step 5: Configure load order
- [ ] Step 6: Export for co-op
- [ ] Step 7: Test
- [ ] Step 8: Player sync docs

## next steps
- Fix download_modio.py: mod.io uses game-specific domains like `g-6715.modapi.io` instead of `api.mod.io`. Try `https://g-6715.modapi.io/v1/games/6715/mods?api_key=...&_q=mystra`
- Find replacement for Teleport Party To You (mod 6956 is 403/hidden). Search Nexus for alternatives.
- Once all mods downloaded, move .pak files from mods/ to BG3 AppData Mods folder
- Launch BG3 Mod Manager, configure load order
- Continue with Steps 5-8

## tools built
- scripts/download_mods.py — Nexus mod downloader (API + streaming requests, skip-existing, progress bars)
- scripts/download_modio.py — mod.io downloader (needs domain fix)
- pyproject.toml — project config with playwright + requests deps
- .venv/ — Python 3.12 virtual environment

---