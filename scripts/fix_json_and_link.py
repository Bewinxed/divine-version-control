#!/usr/bin/env python3
"""
Fix malformed JSON files and link EXISTING commits to ayat.
Does NOT create new commits - that requires agent judgment.
"""

import json
import os
import re
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).parent.parent
COMMITS_DIR = BASE_DIR / "commits" / "authorized"
AYAT_DIR = BASE_DIR / "quran" / "ayat"

# Known commit -> ayat mappings (from existing commits' source_ids)
EXISTING_COMMIT_AYAT = {
    "qibla-to-makkah": ["2:142", "2:143", "2:144", "2:145", "2:149", "2:150"],
    "trinity-refuted": ["4:171", "5:73", "5:116"],
    "isa-not-crucified": ["4:157", "4:158"],
    "seal-of-prophethood": ["33:40"],
    "final-dietary-laws": ["5:3", "5:4", "5:5"],
    "jumuah-instituted": ["62:9", "62:10", "62:11"],
    "isa-confirms-tawheed": ["3:51", "5:72", "19:36"],
    "dietary-relaxation-isa": ["3:50"],
    "ten-commandments": ["2:53", "2:63", "7:145"],
    "sabbath": ["2:65", "4:47", "4:154", "16:124"],
    "kosher-laws": ["3:93", "6:146"],
    "circumcision": ["16:123"],  # Reference to Ibrahim's way
    "initial-tawheed": ["112:1", "112:2", "112:3", "112:4"],
}

def get_ayah_file_path(ayah_id):
    """Convert ayah ID like '2:144' to file path."""
    parts = ayah_id.split(":")
    if len(parts) != 2:
        return None
    try:
        surah = int(parts[0])
        ayah = int(parts[1])
        return AYAT_DIR / f"{surah:03d}" / f"{surah:03d}_{ayah:03d}.json"
    except:
        return None

def fix_json_file(filepath):
    """Attempt to fix common JSON errors in a file."""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()

        # Try to parse as-is first
        try:
            json.loads(content)
            return True  # Already valid
        except json.JSONDecodeError:
            pass

        # Common fixes:
        # 1. Trailing commas before closing braces/brackets
        content = re.sub(r',(\s*[}\]])', r'\1', content)

        # 2. Missing commas between properties
        content = re.sub(r'"\s*\n\s*"', '",\n  "', content)
        content = re.sub(r'}\s*\n\s*"', '},\n  "', content)
        content = re.sub(r']\s*\n\s*"', '],\n  "', content)

        # Try to parse fixed content
        try:
            data = json.loads(content)
            # Write back properly formatted
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            return True
        except json.JSONDecodeError as e:
            print(f"  Could not fix {filepath.name}: {e}")
            return False

    except Exception as e:
        print(f"  Error with {filepath}: {e}")
        return False

def update_ayah_with_commit(ayah_id, commit_id):
    """Update an ayah file with its commit_id."""
    filepath = get_ayah_file_path(ayah_id)
    if not filepath or not filepath.exists():
        return False

    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            ayah = json.load(f)

        ayah['commit_id'] = commit_id
        ayah['updated_at'] = datetime.now().isoformat()

        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(ayah, f, ensure_ascii=False, indent=2)
        return True
    except Exception as e:
        return False

def update_commit_with_ayat(commit_id, ayat_ids):
    """Update a commit file with its ayat_ids array."""
    commit_file = COMMITS_DIR / f"{commit_id}.json"
    if not commit_file.exists():
        return False

    try:
        with open(commit_file, 'r', encoding='utf-8') as f:
            commit = json.load(f)

        commit['ayat_ids'] = ayat_ids
        commit['updated_at'] = datetime.now().isoformat()

        with open(commit_file, 'w', encoding='utf-8') as f:
            json.dump(commit, f, ensure_ascii=False, indent=2)
        return True
    except:
        return False

def main():
    print("="*60)
    print("Fix JSON and Link Existing Commits to Ayat")
    print("="*60)

    # Step 1: Fix malformed JSON in naskh files
    print("\n[1] Fixing malformed JSON files in naskh/ruling_tracks...")
    naskh_dir = BASE_DIR / "quran" / "naskh" / "ruling_tracks"
    if naskh_dir.exists():
        for f in naskh_dir.glob("*.json"):
            if fix_json_file(f):
                print(f"  ✓ {f.name}")
            else:
                print(f"  ✗ {f.name}")

    # Step 2: Fix malformed ayat files (check a sample)
    print("\n[2] Checking ayat files for JSON errors...")
    problem_files = []
    for surah_dir in sorted(AYAT_DIR.iterdir()):
        if not surah_dir.is_dir():
            continue
        for ayah_file in surah_dir.glob("*.json"):
            try:
                with open(ayah_file, 'r') as f:
                    json.load(f)
            except json.JSONDecodeError:
                problem_files.append(ayah_file)
                fix_json_file(ayah_file)

    if problem_files:
        print(f"  Found and attempted to fix {len(problem_files)} files")
    else:
        print("  All ayat files valid!")

    # Step 3: Link existing commits to ayat (bidirectional)
    print("\n[3] Linking existing commits to ayat...")
    for commit_id, ayat_ids in EXISTING_COMMIT_AYAT.items():
        # Update commit with ayat_ids
        if update_commit_with_ayat(commit_id, ayat_ids):
            print(f"  ✓ {commit_id} -> {len(ayat_ids)} ayat")

            # Update each ayah with commit_id
            linked = 0
            for ayah_id in ayat_ids:
                if update_ayah_with_commit(ayah_id, commit_id):
                    linked += 1
            print(f"    Linked back: {linked}/{len(ayat_ids)}")
        else:
            print(f"  ✗ {commit_id} (commit file not found)")

    print("\n" + "="*60)
    print("Done! Existing commits are now linked to their ayat.")
    print("="*60)
    print("\nNEXT STEP: Use agents to create NEW commits for:")
    print("  - Quranic legislative events (fasting, hajj, hijab, etc.)")
    print("  - Each naskh stage as a separate commit")
    print("  - Battle-related legislation")
    print("="*60)

if __name__ == "__main__":
    main()
