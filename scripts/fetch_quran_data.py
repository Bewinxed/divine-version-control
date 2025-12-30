#!/usr/bin/env python3
"""
Bulk Quran Data Fetcher

DETERMINISTIC ONLY - This script:
1. Fetches raw data from quran.com API
2. Stores ONLY what the API returns
3. Sets NO defaults, makes NO interpretations
4. All theological/content fields are left null for agent research

Any field not directly from API is set to null.
"""

import json
import time
import urllib.request
from pathlib import Path

BASE_URL = "https://api.quran.com/api/v4"
OUTPUT_DIR = Path(__file__).parent.parent / "quran"

def fetch_json(url):
    """Fetch JSON from URL with retry."""
    for attempt in range(3):
        try:
            with urllib.request.urlopen(url, timeout=30) as response:
                return json.loads(response.read().decode())
        except Exception as e:
            print(f"  Attempt {attempt+1} failed: {e}")
            time.sleep(2)
    return None

def fetch_all_surahs():
    """Fetch metadata for all 114 surahs."""
    print("Fetching all surahs...")
    data = fetch_json(f"{BASE_URL}/chapters")
    if data:
        return data.get("chapters", [])
    return []

def fetch_surah_info(surah_num):
    """Fetch detailed info for a surah."""
    data = fetch_json(f"{BASE_URL}/chapters/{surah_num}/info")
    if data:
        return data.get("chapter_info", {})
    return {}

def fetch_ayat(surah_num, translation_id=131):
    """Fetch all ayat for a surah with translation."""
    data = fetch_json(f"{BASE_URL}/quran/verses/uthmani?chapter_number={surah_num}")
    translations = fetch_json(f"{BASE_URL}/quran/translations/{translation_id}?chapter_number={surah_num}")

    verses = data.get("verses", []) if data else []
    trans = translations.get("translations", []) if translations else []

    trans_map = {t["resource_id"]: t["text"] for t in trans} if trans else {}

    return verses, trans_map

def create_surah_file(surah, info):
    """Create surah JSON file - ONLY API data, no interpretation."""
    surah_num = surah["id"]
    filename = f"{surah_num:03d}_{surah['name_simple'].lower().replace(' ', '_').replace('-', '_')}.json"
    filepath = OUTPUT_DIR / "surahs" / filename

    # Generate ayah_ids - this is deterministic (just numbering)
    ayah_ids = [f"{surah_num}:{i}" for i in range(1, surah["verses_count"] + 1)]

    # ONLY store what API provides - everything else is null
    surah_obj = {
        # FROM API - authoritative
        "number": surah["id"],
        "name_arabic": surah["name_arabic"],
        "name_transliteration": surah["name_simple"],
        "name_english": surah["translated_name"]["name"],
        "ayah_count": surah["verses_count"],
        "revelation_place": surah["revelation_place"],  # Raw API value
        "revelation_order": surah["revelation_order"],
        "ayah_ids": ayah_ids,

        # FROM API info endpoint
        "api_summary": info.get("short_text") or info.get("text"),

        # AGENT MUST FILL - no defaults
        "revelation_period": None,  # Agent determines from revelation_place
        "juz_start": None,
        "juz_end": None,
        "themes": None,
        "summary": None,
        "naskh_stats": None,
        "first_commit_id": None,

        # Metadata
        "created_at": "2025-12-30T00:00:00Z",
        "updated_at": "2025-12-30T00:00:00Z",
        "status": "api_data_only"
    }

    filepath.parent.mkdir(parents=True, exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(surah_obj, f, ensure_ascii=False, indent=2)

    return filename

def create_ayah_file(surah_num, verse, translation=""):
    """Create ayah JSON file - ONLY API data, no interpretation."""
    ayah_num = verse["verse_key"].split(":")[1]
    folder = OUTPUT_DIR / "ayat" / f"{surah_num:03d}"
    filename = f"{surah_num:03d}_{int(ayah_num):03d}.json"
    filepath = folder / filename

    # ONLY store what API provides - everything else is null
    ayah_obj = {
        # FROM API - authoritative
        "id": verse["verse_key"],
        "surah_number": surah_num,
        "ayah_number": int(ayah_num),
        "juz": verse.get("juz_number"),
        "hizb": verse.get("hizb_number"),
        "rub": verse.get("rub_el_hizb_number"),
        "page_madani": verse.get("page_number"),

        "text": {
            "arabic_uthmani": verse.get("text_uthmani"),
        },

        "translations": {
            "en_sahih": translation if translation else None,
        },

        # AGENT MUST FILL - no defaults, no interpretation
        "revelation": None,
        "levels": None,
        "naskh": None,
        "related_ayat": None,
        "commit_id": None,

        # Metadata
        "created_at": "2025-12-30T00:00:00Z",
        "updated_at": "2025-12-30T00:00:00Z",
        "status": "api_data_only"
    }

    folder.mkdir(parents=True, exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(ayah_obj, f, ensure_ascii=False, indent=2)

    return filename

def main():
    print("=" * 60)
    print("Quran Data Bulk Fetcher")
    print("DETERMINISTIC: Only stores API data, no interpretation")
    print("=" * 60)

    (OUTPUT_DIR / "surahs").mkdir(parents=True, exist_ok=True)
    (OUTPUT_DIR / "ayat").mkdir(parents=True, exist_ok=True)

    surahs = fetch_all_surahs()
    print(f"Fetched {len(surahs)} surahs")

    total_ayat = 0

    for surah in surahs:
        surah_num = surah["id"]
        print(f"\nProcessing Surah {surah_num}: {surah['name_simple']}")

        info = fetch_surah_info(surah_num)
        create_surah_file(surah, info)

        verses, trans_map = fetch_ayat(surah_num)
        print(f"  Fetched {len(verses)} ayat")

        for verse in verses:
            verse_id = verse.get("id", 0)
            translation = trans_map.get(verse_id, "")
            create_ayah_file(surah_num, verse, translation)
            total_ayat += 1

        time.sleep(0.5)

    print("\n" + "=" * 60)
    print(f"Complete! Created {len(surahs)} surah files and {total_ayat} ayah files")
    print("")
    print("STATUS: api_data_only")
    print("Agent must fill ALL null fields through research")
    print("=" * 60)

if __name__ == "__main__":
    main()
