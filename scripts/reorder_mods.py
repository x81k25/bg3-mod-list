"""
Reorder modsettings.lsx according to recommended load order,
then save to both the project export/ dir and the game's AppData.
"""

import os
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path

APPDATA_MODSETTINGS = (
    Path(os.environ["LOCALAPPDATA"])
    / "Larian Studios"
    / "Baldur's Gate 3"
    / "PlayerProfiles"
    / "Public"
    / "modsettings.lsx"
)
EXPORT_DIR = Path(__file__).parent.parent / "export"

# Desired load order by name substring match (case-insensitive).
# Lower index = loaded first. Mods not listed go at the end.
LOAD_ORDER = [
    # 0. Base game (always first)
    "GustavX",
    # 1. Frameworks / UI
    "ImpUI",
    "UtutsCoreLibrary",
    # 2. Classes & Subclasses
    "Artificer",
    "Blood Hunter",
    "Mystic Class",
    "5e Barbarian",
    "5e Fighter",
    "5e Monk",
    "Fantastical Compendium",
    "DnD Expanded",
    # 3. Spells
    "5eSpells",
    "Mystra",
    # 4. Encounters
    "Many More Monsters",
    "Extra encounters",
    "AdditionalEnemies",
    "EncountersOverhaul",
    "Tactician Enhanced",
    # 5. Companions & NPCs
    "Bloodletter",
    "CustomCompanions",
    "Early Access Scenes",
    # 6. Items & Equipment
    "Treasure Trove",
    "Fade's Equipment",
    "BasketEquipment",
    # 7. QoL
    "Better Inventory",
    "ContainersExtended",
    "HighlightEverything",
    "Tooltip Manager",
    "AppearanceEdit",
    "D20Initiative",
    # 8. Progression
    "UnlockLevelCurve",
]


def get_sort_key(mod_node):
    """Return sort index based on LOAD_ORDER."""
    name = ""
    folder = ""
    for attr in mod_node.findall("attribute"):
        if attr.get("id") == "Name":
            name = attr.get("value", "")
        if attr.get("id") == "Folder":
            folder = attr.get("value", "")

    combined = (name + " " + folder).lower()
    for i, pattern in enumerate(LOAD_ORDER):
        if pattern.lower() in combined:
            return i
    return len(LOAD_ORDER)


def main():
    print("=== Reorder modsettings.lsx ===\n")

    # Parse current modsettings
    tree = ET.parse(str(APPDATA_MODSETTINGS))
    root = tree.getroot()

    # Find the Mods children node
    mods_node = None
    for node in root.iter("node"):
        if node.get("id") == "Mods":
            mods_node = node.find("children")
            break

    if mods_node is None:
        print("ERROR: Could not find Mods node")
        return

    # Get all mod entries
    mod_entries = list(mods_node.findall("node"))
    print(f"Found {len(mod_entries)} entries (including GustavX)\n")

    # Show current order
    print("Current order:")
    for i, entry in enumerate(mod_entries):
        name = ""
        for attr in entry.findall("attribute"):
            if attr.get("id") == "Name":
                name = attr.get("value", "")
        print(f"  {i+1:2d}. {name}")

    # Sort
    mod_entries.sort(key=get_sort_key)

    # Rebuild the children node
    for child in list(mods_node):
        mods_node.remove(child)
    for entry in mod_entries:
        mods_node.append(entry)

    print("\nNew order:")
    for i, entry in enumerate(mod_entries):
        name = ""
        for attr in entry.findall("attribute"):
            if attr.get("id") == "Name":
                name = attr.get("value", "")
        print(f"  {i+1:2d}. {name}")

    # Write XML with proper formatting
    ET.indent(tree, space="    ")

    # Save timestamped copy to export/
    from datetime import datetime
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    EXPORT_DIR.mkdir(parents=True, exist_ok=True)
    export_path = EXPORT_DIR / f"modsettings_{timestamp}.lsx"
    tree.write(str(export_path), encoding="unicode", xml_declaration=True)
    print(f"\nSaved: {export_path}")
    print("Import this file in BG3 Mod Manager to apply the load order.")

    print("\nDone!")


if __name__ == "__main__":
    main()
