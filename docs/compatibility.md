# BG3 Mod Compatibility Analysis — REVISED

> **Scope:** Final mod list after resolving all conflicts from the initial review.
> **Date:** 2026-03-20 (revised)
> **Changes applied:** Removed 14 mods (conflicts, abandoned, redundancy, user preference). Added 4 dependencies.

---

## Decisions Applied

| Decision | Removed | Kept / Added |
|----------|---------|-------------|
| Level 13-20 conflict | UnlockLevelCurve (377) | Expansion Level 13-20 (279) |
| Abandoned mod | Lethal AI (1465) | No replacement — Combat Extender is just stat buffs, not smarter AI |
| FED duplicate | FED (13824) | FED AIO (16328) |
| Cleric subclass overlap | 5e Cleric Subclasses Combined (16007) | Cleric Subclasses Baltavi (432) |
| Inventory containers overlap | ContainersExtended (7980) | Bags Bags Bags (880) |
| Feat mods overlap | Essential Feats (5623) | Feats Extra (167) |
| Difficulty tuning | Tactician Enhanced (13685) | Removed — encounters are already stacked |
| Encounter mod trimming | Extra Encounters and Minibosses (15886), Additional Enemies (2393) | Many More Monsters + Encounters Overhaul is enough |
| Spell mod trimming | Advanced Tabletop Spells (14429), Spells Extra (11291) | 5e Spells + Mystra's Spells is enough |
| Secret Scrolls crash risk | Secret Scrolls for 5e Spells (2145) | Removed — nice-to-have, eliminates FixedString overflow risk |
| No CF support | Oath of the Phoenix (4791) | Removed — not in Compatibility Framework wiki |
| User preference | Warlock — The Undead (3045) | Removed |
| Dependencies added | — | Compatibility Framework (1933), UtutsCoreLibrary (11061), JWL Crafting Framework (1624), CF Patch for Modded Subclasses (17062) |

---

## Final Mod List (54 mods)

### Frameworks & Dependencies (load first)

| # | Mod | ID | Category | Notes |
|---|-----|----|----------|-------|
| 1 | Norbyte's Script Extender | tools/ScriptExtender/ | Framework | DWrite.dll — already in package |
| 2 | ImpUI (ImprovedUI) | [N:366](https://www.nexusmods.com/baldursgate3/mods/366) | UI Framework | Prerequisite for many mods |
| 3 | **Compatibility Framework** | [N:1933](https://www.nexusmods.com/baldursgate3/mods/1933) | Framework | NEW DEP — required by subclass mods. Includes Community Library. |
| 4 | **CF Patch for Modded Subclasses** | [N:17062](https://www.nexusmods.com/baldursgate3/mods/17062) | Framework | NEW DEP — prevents older subclass mods from deleting Patch 8's vanilla subclasses |
| 5 | **UtutsCoreLibrary** | [N:11061](https://www.nexusmods.com/baldursgate3/mods/11061) | Framework | NEW DEP — required by Encounters Overhaul Addon |
| 6 | **JWL Crafting Framework** | [N:1624](https://www.nexusmods.com/baldursgate3/mods/1624) | Framework | NEW DEP — required by JWL Soul Smithing |

### Classes & Subclasses

| # | Mod | ID | Category | Notes |
|---|-----|----|----------|-------|
| 7 | Artificer (All Subclasses) | [N:1779](https://www.nexusmods.com/baldursgate3/mods/1779) | Class | 10.2K endorsements |
| 8 | Blood Hunter Expanded | [N:5527](https://www.nexusmods.com/baldursgate3/mods/5527) | Class | |
| 9 | Mystic Class | [N:2786](https://www.nexusmods.com/baldursgate3/mods/2786) | Class | |
| 10 | The Alchemist (Class) | [N:14175](https://www.nexusmods.com/baldursgate3/mods/14175) | Class | NEW — standalone class, does NOT conflict with Artificer |
| 11 | The Psion: UA 2025 | [M:the-psion-unearthed-arcana-2025](https://mod.io/g/baldursgate3/m/the-psion-unearthed-arcana-2025) | Class | NEW — separate from Mystic, fills similar psionic role |
| 12 | 5e Barbarian Subclasses Combined | [N:15141](https://www.nexusmods.com/baldursgate3/mods/15141) | Subclass | |
| 13 | 5e Fighter Subclasses Combined | [N:15060](https://www.nexusmods.com/baldursgate3/mods/15060) | Subclass | |
| 14 | 5e Monk Subclasses Combined | [N:15907](https://www.nexusmods.com/baldursgate3/mods/15907) | Subclass | |
| 15 | 5e Ranger Subclasses Combined | [N:15037](https://www.nexusmods.com/baldursgate3/mods/15037) | Subclass | NEW |
| 16 | Cleric Subclasses (Baltavi) | [N:432](https://www.nexusmods.com/baldursgate3/mods/432) | Subclass | Requires CF 2.0.29+ and CF Patch (17062) |
| 17 | Oath of Conquest Paladin | [N:477](https://www.nexusmods.com/baldursgate3/mods/477) | Subclass | NEW — has CF support |
| 18 | Psionics — Wizard Subclass | [N:10014](https://www.nexusmods.com/baldursgate3/mods/10014) | Subclass | NEW — great multiclass synergy with Mystic |

### Races

| # | Mod | ID | Category | Notes |
|---|-----|----|----------|-------|
| 21 | Fantastical Multiverse | [N:215](https://www.nexusmods.com/baldursgate3/mods/215) | Races | 54 playable races |
| 22 | DnD Expanded | [N:12409](https://www.nexusmods.com/baldursgate3/mods/12409) | Races | Lower activity — verify Patch 8 |

### Spells

| # | Mod | ID | Category | Notes |
|---|-----|----|----------|-------|
| 23 | 5e Spells | [N:125](https://www.nexusmods.com/baldursgate3/mods/125) | Spells | 42K endorsements — core spell mod |
| 24 | Mystra's Spells | [M:mystras-spells](https://mod.io/g/baldursgate3/m/mystras-spells) | Spells | ~135 spells, mod.io only |
| 25 | Metamagic Extended | [N:405](https://www.nexusmods.com/baldursgate3/mods/405) | Spells | NEW — requires SE |

### Encounters & Combat

| # | Mod | ID | Category | Notes |
|---|-----|----|----------|-------|
| 27 | Many More Monsters | [N:11639](https://www.nexusmods.com/baldursgate3/mods/11639) | Encounters | 100+ encounters across all 3 acts |
| 28 | Encounters Overhaul | [N:7740](https://www.nexusmods.com/baldursgate3/mods/7740) | Encounters | New encounters in Acts 1-2 |
| 29 | Encounters Overhaul Addon — 5e Spells | [N:11063](https://www.nexusmods.com/baldursgate3/mods/11063) | Encounters | NEW — requires EO + 5e Spells + UtutsCoreLibrary |
| 30 | NPCs Have Subclasses and Feats | [N:17883](https://www.nexusmods.com/baldursgate3/mods/17883) | Combat | NEW — newer mod, verify Patch 8 |
| 31 | D20 Initiative | [N:12024](https://www.nexusmods.com/baldursgate3/mods/12024) | Combat | Proper d20 initiative rolls |

### Items / Equipment / Loot

| # | Mod | ID | Category | Notes |
|---|-----|----|----------|-------|
| 32 | Basket Full of Equipment | [N:87](https://www.nexusmods.com/baldursgate3/mods/87) | Items | Use SE version, not ModFixer version |
| 33 | The Treasure Trove | [N:12332](https://www.nexusmods.com/baldursgate3/mods/12332) | Items | Confirmed Patch 8 compatible |
| 34 | Legendary Items | [N:146](https://www.nexusmods.com/baldursgate3/mods/146) | Items | NEW — 7.7K endorsements |
| 35 | Rings Expanded | [N:1847](https://www.nexusmods.com/baldursgate3/mods/1847) | Items | NEW — confirmed Patch 8, use Immersive version |
| 36 | JWL Soul Smithing | [N:1626](https://www.nexusmods.com/baldursgate3/mods/1626) | Items | NEW — requires JWL Crafting Framework |
| 37 | Ancient Mega Pack + REL | [M:ancient-mega-pack-rel](https://mod.io/g/baldursgate3/m/ancient-mega-pack-rel) | Items | NEW — REL bundled inside, separate REL mod NOT needed |
| 38 | Fade's Equipment Distribution AIO | [N:16328](https://www.nexusmods.com/baldursgate3/mods/16328) | Items | Replaces FED — load AFTER AMP+REL |
| 39 | FED Adds AMP Random Plugin | [N:17887](https://www.nexusmods.com/baldursgate3/mods/17887) | Items | NEW — load AFTER both AMP+REL and FED AIO |
| 40 | Class-themed Armours + Dyes | [M:additional-class-stlyed-armours-wip1](https://mod.io/g/baldursgate3/m/additional-class-stlyed-armours-wip1) | Items | NEW — mod.io, verify Patch 8 |

### Quests / Story

| # | Mod | ID | Category | Notes |
|---|-----|----|----------|-------|
| 41 | Early Access Scenes Restored | [N:16830](https://www.nexusmods.com/baldursgate3/mods/16830) | Story | |
| 42 | Fangs And Skulls | [N:10618](https://www.nexusmods.com/baldursgate3/mods/10618) | Quest | NEW — released April 2025, verify Patch 8 |
| 43 | Family Legacy | [N:251](https://www.nexusmods.com/baldursgate3/mods/251) | Quest | NEW |

### Companions / NPCs

| # | Mod | ID | Category | Notes |
|---|-----|----|----------|-------|
| 44 | The Bloodletter (Veilyn) | [N:13529](https://www.nexusmods.com/baldursgate3/mods/13529) | Companion | |
| 45 | More Reactive Companions | [N:5447](https://www.nexusmods.com/baldursgate3/mods/5447) | Companion | NEW — 7.6K endorsements, requires SE |
| 46 | Camp Event Overhaul | [N:17753](https://www.nexusmods.com/baldursgate3/mods/17753) | Companion | NEW — newer mod, verify Patch 8 |
| 47 | Call Your Companions | [M:call-your-companions-mm](https://mod.io/g/baldursgate3/m/call-your-companions-mm) | Companion | NEW — mod.io |
| 48 | Better Companion Stats | [M:better-companion-stats](https://mod.io/g/baldursgate3/m/better-companion-stats) | Companion | NEW — mod.io |

### Progression / Feats

| # | Mod | ID | Category | Notes |
|---|-----|----|----------|-------|
| 49 | Expansion Level 13-20 (Configurable) | [N:279](https://www.nexusmods.com/baldursgate3/mods/279) | Progression | Replaces UnlockLevelCurve — framework for level 13+ content |
| 50 | Feats Extra | [N:167](https://www.nexusmods.com/baldursgate3/mods/167) | Feats | NEW — 9.1K endorsements, requires SE |

### Alchemy / Crafting

| # | Mod | ID | Category | Notes |
|---|-----|----|----------|-------|
| 51 | Crafting Skills Extra | [N:299](https://www.nexusmods.com/baldursgate3/mods/299) | Crafting | NEW |
| 52 | Alchemy Solution Transformations | [N:2910](https://www.nexusmods.com/baldursgate3/mods/2910) | Crafting | NEW |

### Quality of Life

| # | Mod | ID | Category | Notes |
|---|-----|----|----------|-------|
| 53 | Better Inventory UI | [N:4597](https://www.nexusmods.com/baldursgate3/mods/4597) | UI | |
| 54 | Highlight Everything | [N:692](https://www.nexusmods.com/baldursgate3/mods/692) | QoL | |
| 55 | Appearance Edit Enhanced | [N:899](https://www.nexusmods.com/baldursgate3/mods/899) | QoL | Requires SE |
| 56 | Follow The Leader | [N:12589](https://www.nexusmods.com/baldursgate3/mods/12589) | QoL | Low activity (16 endorsements) — may be abandoned |
| 57 | WASD Character Movement | [N:781](https://www.nexusmods.com/baldursgate3/mods/781) | NativeMod | Per-player install |
| 58 | Native Camera Tweaks | [N:945](https://www.nexusmods.com/baldursgate3/mods/945) | NativeMod | Per-player install |
| 59 | Party Limit Begone | [N:327](https://www.nexusmods.com/baldursgate3/mods/327) | QoL | NEW — requires `PartyLimitBegonePatcher.bat` for MP |
| 60 | Bags Bags Bags | [N:880](https://www.nexusmods.com/baldursgate3/mods/880) | QoL | NEW — 18.5K endorsements |
| 61 | Faster Turn Based Game | [N:2861](https://www.nexusmods.com/baldursgate3/mods/2861) | QoL | NEW |
| 62 | Auto Send Food to Camp | [N:6086](https://www.nexusmods.com/baldursgate3/mods/6086) | QoL | NEW |

### Cosmetic

| # | Mod | ID | Category | Notes |
|---|-----|----|----------|-------|
| 63 | Tav's Hair Salon | [N:213](https://www.nexusmods.com/baldursgate3/mods/213) | Cosmetic | NEW — 59.6K endorsements |
| 64 | FaerunColors | [M:faeruncolors](https://mod.io/g/baldursgate3/m/faeruncolors) | Cosmetic | NEW — mod.io, lore-friendly dyes |
| 65 | Transmog Enhanced | [N:2922](https://www.nexusmods.com/baldursgate3/mods/2922) | Cosmetic | NEW — requires SE |

---

## Remaining Compatibility Concerns

All critical conflicts have been resolved. These are the remaining items to be aware of.

### Low Risk — Monitor During Play

| # | Concern | Details | What to Watch For |
|---|---------|---------|-------------------|
| 1 | **Mystic Class + The Psion** | Both are psionic-themed full classes. No technical conflict but similar gameplay niche. | Intentional — gives players psionic class options. |
| 2 | **Two encounter mods stacking** | Many More Monsters (100+ encounters) + Encounters Overhaul + its 5e Spells Addon. | Fights may be harder than expected with 4 players. No difficulty tuner now that Tactician Enhanced is removed. |
| 3 | **Encounter Overhaul Addon + enemy subclass mods** | NPCs Have Subclasses and Feats (17883) + Encounters Overhaul Addon both modify enemy abilities. | Possible enemy ability stacking. If enemies feel wildly overpowered, try removing one. |

### Low Activity / Unverified Patch 8 — Verify Before Installing

These mods have low download counts, no explicit Patch 8 tags, or are mod.io-only where status is harder to verify.

| Mod | Concern | Action |
|-----|---------|--------|
| **Follow The Leader (12589)** | 16 endorsements, 467 downloads — extremely low activity | Check Nexus page. May need a different party-follow mod. |
| **The Alchemist (14175)** | No Patch 8 tag found | Check Nexus page for latest update date |
| **Oath of Conquest (477)** | No explicit Patch 8 tag (has CF support) | Check Nexus page |
| **Psionics Wizard (10014)** | No Patch 8 tag | Check Nexus page |
| **The Psion: UA 2025** | mod.io only | Check mod.io page |
| **DnD Expanded (12409)** | 237 endorsements, lower activity | Check Nexus page |
| **NPCs Have Subclasses and Feats (17883)** | Newer mod (184 endorsements) | Check Nexus page |
| **Fangs And Skulls (10618)** | Released April 2025, newer | Check Nexus page |
| **Camp Event Overhaul (17753)** | Newer mod | Check Nexus page |
| **Call Your Companions** | mod.io only | Check mod.io page |
| **Better Companion Stats** | mod.io only | Check mod.io page |
| **Class-themed Armours + Dyes** | mod.io only | Check mod.io page |
| **FaerunColors** | mod.io only | Check mod.io page |

---

## Script Extender Requirements

SE (DWrite.dll) is already in the package. These mods require it — **all co-op players must install SE:**

| Mod | SE Required |
|-----|------------|
| Compatibility Framework (1933) | Yes |
| Cleric Subclasses Baltavi (432) | Yes (via CF) |
| Metamagic Extended (405) | Yes |
| Feats Extra (167) | Yes |
| Transmog Enhanced (2922) | Yes |
| More Reactive Companions (5447) | Yes |
| Faster Turn Based Game (2861) | Likely (MCM) |
| Basket Full of Equipment (87) | Yes (use SE version) |
| Appearance Edit Enhanced (899) | Yes |

---

## Multiplayer Notes

### Party Limit Begone (N:327)

- Requires running `PartyLimitBegonePatcher.bat` on `bg3.exe` for multiplayer
- All players are on Steam PC — this is the best-supported scenario
- Some hardcoded 4-party events may glitch with larger parties (Grymforge boat, camp sleeping) — workarounds exist
- For 4 human players + companions, it should work well
- If Steam matchmaking has issues: launch bg3.exe directly as a workaround

### All-Player Sync

Every co-op player must install identically:
- All `.pak` files in the **exact same load order**
- Script Extender (DWrite.dll)
- `PartyLimitBegonePatcher.bat` applied to their bg3.exe
- NativeMod DLLs (WASD, Camera) — per-player, but recommended all install

---

## Suggested Load Order (Relative Positions)

A full load order requires testing, but these relative constraints matter:

**Load early (frameworks):**
1. ImpUI (366)
2. Compatibility Framework (1933)
3. CF Patch for Modded Subclasses (17062)
4. UtutsCoreLibrary (11061)
5. JWL Crafting Framework (1624)

**Load mid (content — classes before spells before encounters):**
6. Class/subclass mods (Artificer, Blood Hunter, Mystic, Baltavi Clerics, Rangers, etc.)
7. Expansion Level 13-20 (279)
8. Feats Extra (167)
9. 5e Spells (125)
10. Mystra's Spells
11. Metamagic Extended (405)
12. Many More Monsters (11639)
14. Encounters Overhaul (7740)
15. Encounters Overhaul Addon 5e Spells (11063) — AFTER both EO and 5e Spells

**Load mid-late (items):**
16. Basket Full of Equipment (87)
17. The Treasure Trove (12332)
18. Legendary Items (146)
19. Rings Expanded (1847)
20. Ancient Mega Pack + REL (mod.io)
21. Fade's Equipment Distribution AIO (16328) — AFTER AMP+REL
22. FED Adds AMP Random Plugin (17887) — AFTER both AMP+REL and FED AIO
23. JWL Soul Smithing (1626) — AFTER JWL Crafting Framework

**Load late (QoL, cosmetic, companions):**
24. Companion mods
25. QoL mods (Bags, Faster TBG, Auto Food, etc.)
26. Cosmetic mods (Tav's Hair, FaerunColors, Transmog)

---

## Summary

| | Count |
|---|---|
| **Total mods (including frameworks)** | 62 |
| **Framework/dependency mods** | 6 |
| **Content mods** | 56 |
| **Critical conflicts remaining** | 0 |
| **Low-risk concerns to monitor** | 3 |
| **Mods to verify Patch 8 status** | 13 |
| **Mods removed from initial list** | 14 |
| **Dependencies added** | 4 |
