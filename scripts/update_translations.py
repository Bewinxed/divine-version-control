#!/usr/bin/env python3
"""
Update Quran ayat files with proper translations.
Fetches from quran.com API and updates existing draft files.
"""

import json
import os
import time
import urllib.request
from pathlib import Path

BASE_URL = "https://api.quran.com/api/v4"
QURAN_DIR = Path(__file__).parent.parent / "quran"

# Translation IDs from quran.com
TRANSLATIONS = {
    "en_sahih": 20,      # Sahih International
    "en_pickthall": 19,  # Pickthall
    "en_yusuf_ali": 22,  # Yusuf Ali
}

def fetch_json(url):
    """Fetch JSON from URL with retry."""
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req, timeout=30) as response:
                return json.loads(response.read().decode())
        except Exception as e:
            print(f"  Attempt {attempt+1} failed: {e}")
            time.sleep(2)
    return None

def fetch_surah_translations(surah_num, translation_id):
    """Fetch all verses of a surah with a specific translation."""
    all_verses = []
    page = 1

    while True:
        url = f"{BASE_URL}/verses/by_chapter/{surah_num}?translations={translation_id}&per_page=50&page={page}"
        data = fetch_json(url)

        if not data or "verses" not in data:
            break

        verses = data["verses"]
        if not verses:
            break

        all_verses.extend(verses)

        # Check if more pages
        pagination = data.get("pagination", {})
        if page >= pagination.get("total_pages", 1):
            break
        page += 1
        time.sleep(0.1)  # Rate limiting

    return all_verses

def clean_translation_text(text):
    """Clean HTML tags and footnote markers from translation text."""
    if not text:
        return ""
    # Remove <sup> tags (footnotes)
    import re
    text = re.sub(r'<sup[^>]*>.*?</sup>', '', text)
    # Remove other HTML tags
    text = re.sub(r'<[^>]+>', '', text)
    return text.strip()

def update_ayah_file(surah_num, ayah_num, translations_data):
    """Update an ayah file with translations."""
    folder = QURAN_DIR / "ayat" / f"{surah_num:03d}"
    filepath = folder / f"{surah_num:03d}_{ayah_num:03d}.json"

    if not filepath.exists():
        return False

    try:
        with open(filepath, "r", encoding="utf-8") as f:
            ayah = json.load(f)

        # Update translations
        ayah["translations"] = {
            "en_sahih": clean_translation_text(translations_data.get("en_sahih", "")),
            "en_pickthall": clean_translation_text(translations_data.get("en_pickthall", "")),
            "en_yusuf_ali": clean_translation_text(translations_data.get("en_yusuf_ali", "")),
        }

        ayah["updated_at"] = "2025-12-29T00:00:00Z"

        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(ayah, f, ensure_ascii=False, indent=2)

        return True
    except Exception as e:
        print(f"  Error updating {filepath}: {e}")
        return False

def process_surah(surah_num, surah_name):
    """Process all translations for a surah."""
    print(f"\nProcessing Surah {surah_num}: {surah_name}")

    # Fetch all translations
    all_translations = {}

    for trans_key, trans_id in TRANSLATIONS.items():
        print(f"  Fetching {trans_key}...")
        verses = fetch_surah_translations(surah_num, trans_id)

        for verse in verses:
            verse_key = verse.get("verse_key", "")
            if ":" in verse_key:
                ayah_num = int(verse_key.split(":")[1])

                if ayah_num not in all_translations:
                    all_translations[ayah_num] = {}

                # Get translation text
                trans_list = verse.get("translations", [])
                if trans_list:
                    all_translations[ayah_num][trans_key] = trans_list[0].get("text", "")

        time.sleep(0.3)  # Rate limiting between translation fetches

    # Update files
    updated = 0
    for ayah_num, trans_data in all_translations.items():
        if update_ayah_file(surah_num, ayah_num, trans_data):
            updated += 1

    print(f"  Updated {updated} ayat")
    return updated

def get_surah_names():
    """Get surah names from the surahs directory."""
    surahs = {}
    surahs_dir = QURAN_DIR / "surahs"

    for filepath in sorted(surahs_dir.glob("*.json")):
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                data = json.load(f)
                surahs[data["number"]] = data.get("name_transliteration", filepath.stem)
        except:
            pass

    return surahs

def main():
    print("=" * 60)
    print("Quran Translation Updater")
    print("=" * 60)

    surah_names = get_surah_names()
    total_updated = 0

    for surah_num in range(1, 115):
        name = surah_names.get(surah_num, f"Surah {surah_num}")
        updated = process_surah(surah_num, name)
        total_updated += updated
        time.sleep(0.5)  # Rate limiting between surahs

    print("\n" + "=" * 60)
    print(f"Complete! Updated {total_updated} ayat with translations")
    print("=" * 60)

if __name__ == "__main__":
    main()
