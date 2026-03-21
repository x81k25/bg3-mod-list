"""
Extract mod metadata (UUID, Name, Folder, Version) from BG3 .pak files.
Reads the LSPK v18 format and parses meta.lsx from each pak.
Outputs a modsettings.lsx with the correct load order.
"""

import struct
import zlib
import os
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

APPDATA_MODS = Path(os.environ["LOCALAPPDATA"]) / "Larian Studios" / "Baldur's Gate 3" / "Mods"
MODSETTINGS = Path(os.environ["LOCALAPPDATA"]) / "Larian Studios" / "Baldur's Gate 3" / "PlayerProfiles" / "Public" / "modsettings.lsx"

# Desired load order (top = loaded first)
# 1. Frameworks
# 2. Class/race mods
# 3. Spell mods
# 4. Content mods (encounters, companions, items)
# 5. QoL mods
# 6. Progression
LOAD_ORDER = [
    # Frameworks
    "ImpUI",
    # Classes & Subclasses
    "Artificer",
    "BloodHunterExpanded",
    "MysticClass",
    "BarbarianSubclasses5eCombined",
    "FighterSubclasses5eCombined",
    "MonkSubclasses5eCombined",
    "Fantastical Compendium",
    "DnD_Expanded",
    # Spells
    "5eSpells",
    "MystrasSpells",
    # Encounters
    "ManyMoreMonsters",
    "Extra encounters",
    "AdditionalEnemies",
    "EncountersOverhaul",
    "tacticianenhanced",
    # Companions & NPCs
    "Veilyn",  # The Bloodletter
    "CustomCompanions",
    "HT_EA-Restored",
    # Items & Equipment
    "The_Treasure_Trove",
    "FED",
    "BasketEquipmentSFW",
    # QoL
    "BetterInventoryUI",
    "ContainersExtended",
    "HighlightEverything",
    "AppearanceEditEnhanced",
    "D20Initiative",
    # Progression
    "UnlockLevelCurve",
]


def try_decompress(data, uncompressed_size=0):
    """Try various decompression methods."""
    # Try zlib
    try:
        return zlib.decompress(data)
    except zlib.error:
        pass
    # Try raw deflate
    try:
        return zlib.decompress(data, -15)
    except zlib.error:
        pass
    # Try LZ4
    try:
        import lz4.block
        return lz4.block.decompress(data, uncompressed_size=uncompressed_size)
    except ImportError:
        pass
    except Exception:
        pass
    return None


def read_lspk_v18(pak_path):
    """Read LSPK v18 file table and extract meta.lsx content."""
    with open(pak_path, "rb") as f:
        magic = f.read(4)
        if magic != b"LSPK":
            return None

        version = struct.unpack("<I", f.read(4))[0]
        if version != 18:
            print(f"  LSPK version {version} (expected 18)")
            return None

        table_offset = struct.unpack("<q", f.read(8))[0]
        table_size_compressed = struct.unpack("<I", f.read(4))[0]
        table_size_uncompressed = struct.unpack("<I", f.read(4))[0]
        _priority = struct.unpack("<B", f.read(1))[0]
        _hash = f.read(16)
        num_parts = struct.unpack("<H", f.read(2))[0]
        num_files = struct.unpack("<I", f.read(4))[0]

        # Read compressed file table
        f.seek(table_offset)
        compressed_table = f.read(table_size_compressed)

        # Decompress
        table_data = try_decompress(compressed_table, table_size_uncompressed)
        if table_data is None:
            print(f"  Could not decompress file table")
            return None

        # Parse file entries (each 272 bytes in v18)
        entry_size = 272
        meta_entry = None
        for i in range(num_files):
            offset = i * entry_size
            if offset + entry_size > len(table_data):
                break

            name_bytes = table_data[offset:offset + 256]
            name = name_bytes.split(b"\x00")[0].decode("utf-8", errors="ignore")

            if name.endswith("meta.lsx"):
                # Parse file location info
                info_offset = offset + 256
                data_offset_in_archive = struct.unpack("<I", table_data[info_offset:info_offset + 4])[0]
                # Part index
                archive_part = struct.unpack("<I", table_data[info_offset + 4:info_offset + 8])[0]
                # Compression + sizes
                flags = struct.unpack("<B", table_data[info_offset + 8:info_offset + 9])[0]
                size_compressed = struct.unpack("<I", table_data[info_offset + 9:info_offset + 13])[0]
                size_uncompressed = struct.unpack("<I", table_data[info_offset + 13:info_offset + 17])[0]

                # Compute actual offset: v18 uses 64-bit offsets
                # The offset is stored as a combination
                offset_in_file_raw = struct.unpack("<Q", table_data[info_offset:info_offset + 8])[0]
                # Actually v18 packs: offset (32-bit) | archivePart (32-bit)
                # Let me re-read properly
                # Entry layout after name (256 bytes):
                # uint32 OffsetInFile1 (low bits)
                # uint16 OffsetInFile2 (high bits, shift left 32) — ACTUALLY:
                # The format varies. Let's try reading the file directly at data_offset_in_archive

                f.seek(data_offset_in_archive)
                raw = f.read(size_compressed)

                if size_compressed == size_uncompressed or flags == 0:
                    content = raw
                else:
                    content = try_decompress(raw, size_uncompressed)
                    if content is None:
                        # Try reading uncompressed
                        content = raw

                meta_entry = {"name": name, "content": content}
                break

        return meta_entry


def parse_meta_lsx(content):
    """Parse meta.lsx XML to extract mod info."""
    try:
        if isinstance(content, bytes):
            text = content.decode("utf-8", errors="ignore")
        else:
            text = content

        # Clean up any null bytes
        text = text.replace("\x00", "")

        root = ET.fromstring(text)
        info = {}

        # Find ModuleInfo node
        for node in root.iter("node"):
            if node.get("id") == "ModuleInfo":
                for attr in node.findall("attribute"):
                    aid = attr.get("id")
                    val = attr.get("value")
                    if aid in ("UUID", "Name", "Folder", "Version64", "MD5", "PublishHandle"):
                        info[aid] = val

        return info
    except ET.ParseError as e:
        print(f"  XML parse error: {e}")
        return None


def sort_key(mod_info):
    """Return sort index based on LOAD_ORDER."""
    name = mod_info.get("Name", "")
    folder = mod_info.get("Folder", "")
    uuid = mod_info.get("UUID", "")

    for i, pattern in enumerate(LOAD_ORDER):
        if pattern.lower() in name.lower() or pattern.lower() in folder.lower():
            return i

    # Unknown mods go at the end
    return len(LOAD_ORDER)


def generate_modsettings(mods_info):
    """Generate modsettings.lsx XML."""
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        "<save>",
        '    <version major="4" minor="8" revision="0" build="700"/>',
        '    <region id="ModuleSettings">',
        '        <node id="root">',
        "            <children>",
        '                <node id="Mods">',
        "                    <children>",
        # GustavX (base game) always first
        '                        <node id="ModuleShortDesc">',
        '                            <attribute id="Folder" type="LSString" value="GustavX"/>',
        '                            <attribute id="MD5" type="LSString" value="ef3fcba3f3684b3088ad1f9874d4957c"/>',
        '                            <attribute id="Name" type="LSString" value="GustavX"/>',
        '                            <attribute id="PublishHandle" type="uint64" value="0"/>',
        '                            <attribute id="UUID" type="guid" value="cb555efe-2d9e-131f-8195-a89329d218ea"/>',
        '                            <attribute id="Version64" type="int64" value="145241946983300916"/>',
        "                        </node>",
    ]

    for mod in mods_info:
        lines.append('                        <node id="ModuleShortDesc">')
        lines.append(f'                            <attribute id="Folder" type="LSString" value="{mod.get("Folder", "")}"/>')
        lines.append(f'                            <attribute id="MD5" type="LSString" value="{mod.get("MD5", "")}"/>')
        lines.append(f'                            <attribute id="Name" type="LSString" value="{mod.get("Name", "")}"/>')
        lines.append(f'                            <attribute id="PublishHandle" type="uint64" value="{mod.get("PublishHandle", "0")}"/>')
        lines.append(f'                            <attribute id="UUID" type="guid" value="{mod.get("UUID", "")}"/>')
        lines.append(f'                            <attribute id="Version64" type="int64" value="{mod.get("Version64", "36028797018963968")}"/>')
        lines.append("                        </node>")

    lines.extend([
        "                    </children>",
        "                </node>",
        "            </children>",
        "        </node>",
        "    </region>",
        "</save>",
    ])

    return "\n".join(lines)


def main():
    print("=== BG3 Mod Metadata Extractor ===\n")

    pak_files = sorted(APPDATA_MODS.glob("*.pak"))
    print(f"Found {len(pak_files)} .pak files\n")

    all_mods = []
    failed = []

    for pak in pak_files:
        print(f"Reading: {pak.name}")
        meta = read_lspk_v18(pak)
        if meta and meta.get("content"):
            info = parse_meta_lsx(meta["content"])
            if info and info.get("UUID"):
                print(f"  -> {info.get('Name')} [{info.get('UUID')}]")
                all_mods.append(info)
            else:
                print(f"  -> Could not parse meta.lsx")
                failed.append(pak.name)
        else:
            print(f"  -> No meta.lsx found")
            failed.append(pak.name)

    # Sort by load order
    all_mods.sort(key=sort_key)

    print(f"\n=== Load Order ({len(all_mods)} mods) ===\n")
    for i, mod in enumerate(all_mods, 1):
        print(f"  {i:2d}. {mod.get('Name', '?'):45s} [{mod.get('UUID', '?')}]")

    if failed:
        print(f"\n=== Failed to read ({len(failed)}) ===")
        for f in failed:
            print(f"  - {f}")

    # Generate modsettings.lsx
    lsx = generate_modsettings(all_mods)

    # Save backup
    if MODSETTINGS.exists():
        backup = MODSETTINGS.with_suffix(".lsx.bak")
        import shutil
        shutil.copy2(MODSETTINGS, backup)
        print(f"\nBacked up: {backup}")

    # Save to repo first
    repo_path = Path(__file__).parent.parent / "export" / "modsettings.lsx"
    repo_path.parent.mkdir(parents=True, exist_ok=True)
    repo_path.write_text(lsx, encoding="utf-8")
    print(f"Saved to repo: {repo_path}")

    # Also save to game
    MODSETTINGS.write_text(lsx, encoding="utf-8")
    print(f"Saved to game: {MODSETTINGS}")

    print("\nDone!")


if __name__ == "__main__":
    main()
