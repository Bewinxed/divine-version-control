#!/usr/bin/env python3
"""
Batch Ayat Enrichment Applier

DETERMINISTIC ONLY - This script:
1. Reads agent-provided enrichment JSON
2. Applies EXACTLY what agent provides to ayah files
3. Does NO interpretation, NO defaults, NO validation of content

The --generate mode just lists ayah IDs - agent must research and provide all values.

Workflow:
1. Run: python3 scripts/enrich_ayat_batch.py --list 2
   (Outputs list of ayah IDs in surah 2 for agent reference)
2. Agent researches and provides complete enrichment JSON
3. Run: python3 scripts/enrich_ayat_batch.py --apply enrichments.jsonl
"""

import json
import sys
import argparse
from pathlib import Path

BASE_DIR = Path(__file__).parent.parent
AYAT_DIR = BASE_DIR / "quran" / "ayat"

def load_json(filepath):
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    except:
        return None

def save_json(filepath, data):
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def list_ayat(surah_num):
    """List ayah IDs in a surah - agent uses this for reference."""
    surah_dir = AYAT_DIR / f"{surah_num:03d}"

    if not surah_dir.exists():
        print(f"Surah {surah_num} not found. Run fetch_quran_data.py first.", file=sys.stderr)
        return

    print(f"# Ayat in Surah {surah_num}", file=sys.stderr)
    print(f"# Agent must research and provide enrichment for each", file=sys.stderr)

    for ayah_file in sorted(surah_dir.glob('*.json')):
        ayah = load_json(ayah_file)
        if ayah:
            print(ayah.get('id', ''))

def apply_enrichments(input_file):
    """Apply agent-provided enrichments to ayah files."""
    updated = 0
    failed = 0

    with open(input_file, 'r', encoding='utf-8') as f:
        for line_num, line in enumerate(f, 1):
            line = line.strip()
            if not line or line.startswith('#'):
                continue

            try:
                enrichment = json.loads(line)
            except json.JSONDecodeError as e:
                print(f"ERROR line {line_num}: Invalid JSON - {e}", file=sys.stderr)
                failed += 1
                continue

            ayah_id = enrichment.get('ayah_id')
            if not ayah_id or ':' not in ayah_id:
                print(f"ERROR line {line_num}: Missing or invalid ayah_id", file=sys.stderr)
                failed += 1
                continue

            surah, ayah_num = ayah_id.split(':')
            ayah_file = AYAT_DIR / f"{int(surah):03d}" / f"{int(surah):03d}_{int(ayah_num):03d}.json"

            if not ayah_file.exists():
                print(f"ERROR: File not found: {ayah_file}", file=sys.stderr)
                failed += 1
                continue

            ayah = load_json(ayah_file)
            if not ayah:
                print(f"ERROR: Could not load: {ayah_file}", file=sys.stderr)
                failed += 1
                continue

            # Apply EXACTLY what agent provides - no transformation
            for key, value in enrichment.items():
                if key == 'ayah_id':
                    continue  # Skip the ID field
                ayah[key] = value

            ayah['status'] = 'enriched'
            ayah['updated_at'] = '2025-12-30T00:00:00Z'

            save_json(ayah_file, ayah)
            print(f"Updated: {ayah_id}")
            updated += 1

    print(f"\nUpdated: {updated}, Failed: {failed}")

    if failed > 0:
        sys.exit(1)

def main():
    parser = argparse.ArgumentParser(description='Batch ayat enrichment applier')
    parser.add_argument('--list', type=int, metavar='SURAH', help='List ayah IDs in surah')
    parser.add_argument('--apply', type=str, metavar='FILE', help='Apply enrichments from JSONL file')

    args = parser.parse_args()

    if args.list:
        list_ayat(args.list)
    elif args.apply:
        apply_enrichments(args.apply)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
