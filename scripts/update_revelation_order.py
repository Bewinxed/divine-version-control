#!/usr/bin/env python3
"""
Update ayah files with revelation order and period from the revelation index.
"""

import json
from pathlib import Path

QURAN_DIR = Path(__file__).parent.parent / "quran"

def load_revelation_index():
    """Load the revelation order index."""
    index_path = QURAN_DIR / "revelation" / "index.json"
    with open(index_path, "r", encoding="utf-8") as f:
        return json.load(f)

def build_surah_lookup(index):
    """Build a lookup table: surah_number -> {revelation_order, period, notes}"""
    lookup = {}
    for entry in index["surah_revelation_order"]["order"]:
        lookup[entry["surah"]] = {
            "revelation_order": entry["revelation_order"],
            "period": entry["period"],
            "notes": entry.get("notes")
        }
    return lookup

def build_ayah_events(index):
    """Build a lookup for specific ayah revelation events."""
    events = {}

    # First revelations
    for item in index["known_ayah_revelations"]["first_revelations"]:
        events[item["ayah_id"]] = {
            "event": item["event"],
            "date": item.get("date"),
            "context": item["context"]
        }

    # Last revelations
    for item in index["known_ayah_revelations"]["last_revelations"]:
        events[item["ayah_id"]] = {
            "event": item["event"],
            "date": item.get("date"),
            "context": item["context"]
        }

    # Major events
    for item in index["known_ayah_revelations"]["major_events"]:
        events[item["ayah_id"]] = {
            "event": item["event"],
            "date": item.get("date"),
            "location": item.get("location"),
            "context": item["context"]
        }

    return events

def update_ayah_files(surah_lookup, ayah_events):
    """Update all ayah files with revelation data."""
    ayat_dir = QURAN_DIR / "ayat"
    updated = 0

    for surah_folder in sorted(ayat_dir.iterdir()):
        if not surah_folder.is_dir():
            continue

        surah_num = int(surah_folder.name)
        surah_info = surah_lookup.get(surah_num, {})

        for ayah_file in sorted(surah_folder.glob("*.json")):
            try:
                with open(ayah_file, "r", encoding="utf-8") as f:
                    ayah = json.load(f)

                # Update revelation info from surah
                ayah["revelation"]["period"] = surah_info.get("period", "")
                ayah["revelation"]["order_in_revelation"] = surah_info.get("revelation_order")

                # Check for specific ayah events
                ayah_id = ayah.get("id", "")
                if ayah_id in ayah_events:
                    event = ayah_events[ayah_id]
                    ayah["revelation"]["historical_context"] = event.get("context")
                    if event.get("date"):
                        ayah["revelation"]["revelation_date"] = event["date"]
                    if event.get("event"):
                        ayah["revelation"]["revelation_event"] = event["event"]

                # Also check for range matches (e.g., "96:1-5")
                for event_key, event in ayah_events.items():
                    if "-" in event_key:
                        parts = event_key.split(":")
                        if len(parts) == 2:
                            event_surah = int(parts[0])
                            range_parts = parts[1].split("-")
                            if len(range_parts) == 2:
                                start, end = int(range_parts[0]), int(range_parts[1])
                                if ayah["surah_number"] == event_surah and start <= ayah["ayah_number"] <= end:
                                    ayah["revelation"]["historical_context"] = event.get("context")
                                    if event.get("date"):
                                        ayah["revelation"]["revelation_date"] = event["date"]
                                    if event.get("event"):
                                        ayah["revelation"]["revelation_event"] = event["event"]

                with open(ayah_file, "w", encoding="utf-8") as f:
                    json.dump(ayah, f, ensure_ascii=False, indent=2)

                updated += 1

            except Exception as e:
                print(f"Error processing {ayah_file}: {e}")

    return updated

def update_surah_files(surah_lookup):
    """Update surah files with revelation order."""
    surahs_dir = QURAN_DIR / "surahs"
    updated = 0

    for surah_file in sorted(surahs_dir.glob("*.json")):
        try:
            with open(surah_file, "r", encoding="utf-8") as f:
                surah = json.load(f)

            surah_num = surah.get("number")
            if surah_num in surah_lookup:
                info = surah_lookup[surah_num]
                surah["revelation_order"] = info["revelation_order"]
                surah["revelation_period"] = info["period"]

                with open(surah_file, "w", encoding="utf-8") as f:
                    json.dump(surah, f, ensure_ascii=False, indent=2)

                updated += 1

        except Exception as e:
            print(f"Error processing {surah_file}: {e}")

    return updated

def main():
    print("=" * 60)
    print("Revelation Order Updater")
    print("=" * 60)

    print("\nLoading revelation index...")
    index = load_revelation_index()

    print("Building lookup tables...")
    surah_lookup = build_surah_lookup(index)
    ayah_events = build_ayah_events(index)

    print(f"Found {len(surah_lookup)} surahs in order")
    print(f"Found {len(ayah_events)} specific ayah events")

    print("\nUpdating surah files...")
    surah_count = update_surah_files(surah_lookup)
    print(f"Updated {surah_count} surah files")

    print("\nUpdating ayah files...")
    ayah_count = update_ayah_files(surah_lookup, ayah_events)
    print(f"Updated {ayah_count} ayah files")

    print("\n" + "=" * 60)
    print("Complete!")
    print("=" * 60)

if __name__ == "__main__":
    main()
