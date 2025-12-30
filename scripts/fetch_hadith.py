#!/usr/bin/env python3
"""
Bulk Hadith Fetcher
Fetches hadith from sunnah.com API and saves as JSON.
Saves tokens by doing HTTP fetches in scripts rather than agent web fetches.
"""

import json
import os
import time
import urllib.request
import re
from pathlib import Path
from html import unescape

OUTPUT_DIR = Path(__file__).parent.parent / "sources" / "hadith"

# Common hadith referenced in commits
HADITH_REFS = [
    # Format: (collection, number, description)
    ("bukhari", 1, "Actions by intentions"),
    ("bukhari", 8, "Five pillars"),
    ("bukhari", 7563, "No prophet after me"),
    ("muslim", 1, "Islam, Iman, Ihsan"),
    ("muslim", 810, "Ayat al-Kursi greatest ayah"),
    ("muslim", 1218, "Hajj rituals"),
    ("abudawud", 495, "Prayer times"),
    ("tirmidhi", 616, "Fasting regulations"),
    ("nasai", 2435, "Zakat amounts"),
    ("ibnmajah", 1395, "Jumu'ah obligation"),
]

def fetch_html(url):
    """Fetch HTML from URL."""
    headers = {'User-Agent': 'Mozilla/5.0 (compatible; research bot)'}
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=30) as response:
            return response.read().decode('utf-8')
    except Exception as e:
        print(f"  Error fetching {url}: {e}")
        return None

def extract_hadith_text(html):
    """Extract hadith text from sunnah.com HTML."""
    if not html:
        return None, None

    # Extract Arabic text
    arabic_match = re.search(r'<div class="arabic_hadith_full[^"]*"[^>]*>(.*?)</div>', html, re.DOTALL)
    arabic = ""
    if arabic_match:
        arabic = re.sub(r'<[^>]+>', '', arabic_match.group(1)).strip()
        arabic = unescape(arabic)

    # Extract English text
    english_match = re.search(r'<div class="text_details[^"]*"[^>]*>(.*?)</div>', html, re.DOTALL)
    english = ""
    if english_match:
        english = re.sub(r'<[^>]+>', '', english_match.group(1)).strip()
        english = unescape(english)

    # Try alternate pattern
    if not english:
        english_match = re.search(r'<div class="englishcontainer"[^>]*>(.*?)</div>', html, re.DOTALL)
        if english_match:
            english = re.sub(r'<[^>]+>', '', english_match.group(1)).strip()
            english = unescape(english)

    return arabic, english

def get_grading(html):
    """Extract hadith grading from HTML."""
    if not html:
        return "unknown"

    html_lower = html.lower()
    if "sahih" in html_lower:
        return "sahih"
    elif "hasan" in html_lower:
        return "hasan"
    elif "da'if" in html_lower or "daif" in html_lower:
        return "daif"
    return "unknown"

def create_hadith_file(collection, number, arabic, english, grading):
    """Create hadith JSON file."""
    hadith_id = f"hadith:{collection}:{number}"
    filename = f"{collection}_{number}.json"
    filepath = OUTPUT_DIR / filename

    collection_names = {
        "bukhari": "Sahih al-Bukhari",
        "muslim": "Sahih Muslim",
        "abudawud": "Sunan Abu Dawud",
        "tirmidhi": "Jami at-Tirmidhi",
        "nasai": "Sunan an-Nasa'i",
        "ibnmajah": "Sunan Ibn Majah",
    }

    hadith_obj = {
        "id": hadith_id,
        "type": "hadith",
        "arabic_text": arabic,
        "english_text": english,
        "urls": {
            "primary": f"https://sunnah.com/{collection}:{number}",
        },
        "attribution": f"{collection_names.get(collection, collection)} {number}",
        "collection": collection_names.get(collection, collection),
        "reference_number": str(number),
        "grading": grading,
        "retrieved_at": "2025-12-30T00:00:00Z",
        "verified": False,
        "notes": ""
    }

    filepath.parent.mkdir(parents=True, exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(hadith_obj, f, ensure_ascii=False, indent=2)

    return filename

def main():
    print("=" * 60)
    print("Hadith Bulk Fetcher")
    print("=" * 60)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    fetched = 0
    failed = 0

    for collection, number, desc in HADITH_REFS:
        print(f"\nFetching {collection}:{number} - {desc}")

        url = f"https://sunnah.com/{collection}:{number}"
        html = fetch_html(url)

        if html:
            arabic, english = extract_hadith_text(html)
            grading = get_grading(html)

            if english or arabic:
                filename = create_hadith_file(collection, number, arabic or "", english or "", grading)
                print(f"  Saved: {filename}")
                fetched += 1
            else:
                print(f"  Could not extract text")
                failed += 1
        else:
            failed += 1

        time.sleep(1)  # Rate limiting

    print("\n" + "=" * 60)
    print(f"Complete! Fetched: {fetched}, Failed: {failed}")
    print("=" * 60)

if __name__ == "__main__":
    main()
