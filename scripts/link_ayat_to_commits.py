#!/usr/bin/env python3
"""
Link Ayat to Commits
Scans all commits for source_ids and ayat_ids, then updates the corresponding
ayah files with commit_id references.

Saves tokens by automating the cross-linking that agents would otherwise do manually.
"""

import json
import re
from pathlib import Path

BASE_DIR = Path(__file__).parent.parent
COMMITS_DIR = BASE_DIR / "commits"
AYAT_DIR = BASE_DIR / "quran" / "ayat"

def parse_quran_ref(ref):
    """Parse quran:S:A or S:A format to (surah, ayah)."""
    ref = ref.replace('quran:', '')

    # Handle ranges like 2:142-145
    if '-' in ref:
        base, end = ref.split('-')
        parts = base.split(':')
        if len(parts) == 2:
            surah = int(parts[0])
            start_ayah = int(parts[1])
            end_ayah = int(end)
            return [(surah, a) for a in range(start_ayah, end_ayah + 1)]

    # Single verse
    parts = ref.split(':')
    if len(parts) == 2:
        try:
            return [(int(parts[0]), int(parts[1]))]
        except ValueError:
            return []
    return []

def get_ayah_file(surah, ayah):
    """Get path to ayah file."""
    return AYAT_DIR / f"{surah:03d}" / f"{surah:03d}_{ayah:03d}.json"

def load_json(filepath):
    """Load JSON file."""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    except:
        return None

def save_json(filepath, data):
    """Save JSON file."""
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def main():
    print("=" * 60)
    print("Linking Ayat to Commits")
    print("=" * 60)

    # Collect all ayah references from commits
    ayah_to_commit = {}  # (surah, ayah) -> commit_id

    for subdir in ['authorized', 'unauthorized']:
        commit_dir = COMMITS_DIR / subdir
        if not commit_dir.exists():
            continue

        for filepath in commit_dir.glob('*.json'):
            commit = load_json(filepath)
            if not commit:
                continue

            commit_id = commit.get('id', filepath.stem)

            # Get references from source_ids
            for ref in commit.get('source_ids', []):
                if ref.startswith('quran:'):
                    for surah, ayah in parse_quran_ref(ref):
                        ayah_to_commit[(surah, ayah)] = commit_id

            # Get references from ayat_ids (explicit)
            for ref in commit.get('ayat_ids', []):
                for surah, ayah in parse_quran_ref(ref):
                    ayah_to_commit[(surah, ayah)] = commit_id

    print(f"Found {len(ayah_to_commit)} ayah-to-commit links")

    # Update ayah files
    updated = 0
    missing = 0

    for (surah, ayah), commit_id in ayah_to_commit.items():
        ayah_file = get_ayah_file(surah, ayah)

        if not ayah_file.exists():
            missing += 1
            continue

        ayah_data = load_json(ayah_file)
        if not ayah_data:
            continue

        # Only update if different
        current = ayah_data.get('commit_id')
        if current != commit_id:
            ayah_data['commit_id'] = commit_id
            save_json(ayah_file, ayah_data)
            updated += 1

    print(f"Updated: {updated} ayah files")
    print(f"Missing: {missing} ayah files (run fetch_quran_data.py first)")
    print("=" * 60)

if __name__ == "__main__":
    main()
