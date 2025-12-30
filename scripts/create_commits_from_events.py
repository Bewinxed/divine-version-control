#!/usr/bin/env python3
"""
Convert revelation events to commits and link ayat.
This creates the proper git-model linkage between:
- Revelation events → Commits
- Commits → Ayat (via commit_id)
- Ayat → Commits (via source_ids)
"""

import json
import os
import re
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).parent.parent
EVENTS_DIR = BASE_DIR / "quran" / "revelation" / "events"
COMMITS_DIR = BASE_DIR / "commits" / "authorized"
AYAT_DIR = BASE_DIR / "quran" / "ayat"
NASKH_DIR = BASE_DIR / "quran" / "naskh"

# Timeline order for parent chain (revelation order)
TIMELINE = [
    # Pre-Islamic prophets (already have commits)
    "initial-tawheed",
    "circumcision",
    "hajj-origins",
    # Mosaic era
    "ten-commandments",
    "sabbath",
    "kosher-laws",
    # Isa era
    "isa-confirms-tawheed",
    "dietary-relaxation-isa",
    # Muhammad era - THESE NEED TO BE CREATED/LINKED
    "first-revelation",
    "wine-prohibition-stage-1",
    "night-prayer-obligatory",
    "hijra-permission",
    "qibla-to-makkah",
    "fasting-prescribed",
    "wine-prohibition-stage-2",
    "wine-prohibition-stage-3",
    "inheritance-revealed",
    "hijab-revealed",
    "wine-prohibition-final",
    "perfection-of-religion",
    "seal-of-prophethood",
]

def parse_ayah_ids(ayah_ids):
    """Parse ayah IDs like '2:142-145' into individual IDs."""
    result = []
    for aid in ayah_ids:
        if isinstance(aid, str):
            # Handle ranges like "8:1-19"
            match = re.match(r'(\d+):(\d+)-(\d+)', aid)
            if match:
                surah = int(match.group(1))
                start = int(match.group(2))
                end = int(match.group(3))
                for ayah in range(start, end + 1):
                    result.append(f"{surah}:{ayah}")
            else:
                # Single ayah like "2:255"
                result.append(aid)
    return result

def get_ayah_file_path(ayah_id):
    """Convert ayah ID like '2:144' to file path."""
    parts = ayah_id.split(":")
    if len(parts) != 2:
        return None
    surah = int(parts[0])
    ayah = int(parts[1])
    return AYAT_DIR / f"{surah:03d}" / f"{surah:03d}_{ayah:03d}.json"

def update_ayah_with_commit(ayah_id, commit_id):
    """Update an ayah file with its commit_id."""
    filepath = get_ayah_file_path(ayah_id)
    if not filepath or not filepath.exists():
        print(f"  Warning: Ayah file not found: {ayah_id}")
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
        print(f"  Error updating {ayah_id}: {e}")
        return False

def create_commit_from_event(event_file, event_data, parent_id=None):
    """Create a commit JSON from a revelation event."""

    # Generate commit ID from event
    event_id = event_data.get('id', event_file.stem)
    commit_id = event_id.replace('rev-', '').replace('_', '-')

    # Get ayah IDs
    raw_ayat = event_data.get('ayah_ids', [])
    ayat_ids = parse_ayah_ids(raw_ayat)

    # Build source IDs
    source_ids = [f"quran:{aid}" for aid in raw_ayat[:10]]  # First 10

    # Determine change type
    change_type = "addition"
    if 'naskh' in event_file.stem or 'abrogat' in str(event_data).lower():
        change_type = "abrogation"
    elif 'confirm' in str(event_data).lower():
        change_type = "confirmation"

    # Build commit object
    commit = {
        "id": commit_id,
        "parent_ids": [parent_id] if parent_id else [],
        "branch_id": "main",

        "title": event_data.get('event', event_file.stem.replace('_', ' ').title()),
        "description": event_data.get('context', '')[:500],

        "authorized": True,
        "change_type": change_type,
        "category": determine_category(event_data),

        "prophet": "Muhammad",
        "revelation_source": "quran",

        "ayat_ids": ayat_ids,

        "affects": {
            "topic": event_data.get('event', ''),
            "previous_state": "",
            "new_state": event_data.get('context', '')[:200]
        },

        "source_ids": source_ids,

        "date": event_data.get('date', {}),
        "location": event_data.get('location', ''),

        "created_at": datetime.now().isoformat(),
        "updated_at": datetime.now().isoformat(),
        "status": "complete"
    }

    return commit_id, commit, ayat_ids

def determine_category(event_data):
    """Determine commit category from event data."""
    event = str(event_data).lower()
    if 'battle' in event or 'expedition' in event or 'jihad' in event:
        return "fiqh"
    elif 'prayer' in event or 'salah' in event or 'qibla' in event:
        return "worship"
    elif 'wine' in event or 'food' in event or 'dietary' in event:
        return "fiqh"
    elif 'marriage' in event or 'inherit' in event or 'hijab' in event:
        return "fiqh"
    elif 'trinity' in event or 'tawheed' in event or 'crucif' in event:
        return "aqeedah"
    else:
        return "fiqh"

def process_event_file(event_file, parent_id):
    """Process a single event file."""
    print(f"\nProcessing: {event_file.name}")

    try:
        with open(event_file, 'r', encoding='utf-8') as f:
            event_data = json.load(f)
    except Exception as e:
        print(f"  Error reading: {e}")
        return None, parent_id

    # Create commit
    commit_id, commit, ayat_ids = create_commit_from_event(event_file, event_data, parent_id)

    # Save commit
    commit_file = COMMITS_DIR / f"{commit_id}.json"
    with open(commit_file, 'w', encoding='utf-8') as f:
        json.dump(commit, f, ensure_ascii=False, indent=2)
    print(f"  Created commit: {commit_id}")

    # Link ayat to commit
    linked = 0
    for ayah_id in ayat_ids:
        if update_ayah_with_commit(ayah_id, commit_id):
            linked += 1
    print(f"  Linked {linked}/{len(ayat_ids)} ayat")

    return commit_id, commit_id  # Return new commit as next parent

def update_existing_commits():
    """Update existing commits with ayat_ids and link back."""
    print("\n" + "="*60)
    print("Updating existing commits with ayat links...")
    print("="*60)

    # Map of existing commits to their ayat
    existing_commits = {
        "qibla-to-makkah": ["2:142", "2:143", "2:144", "2:145", "2:149", "2:150"],
        "trinity-refuted": ["4:171", "5:73", "5:116", "112:1", "112:2", "112:3", "112:4"],
        "isa-not-crucified": ["4:157", "4:158"],
        "seal-of-prophethood": ["33:40"],
        "final-dietary-laws": ["5:3", "5:4", "5:5", "6:145", "16:115"],
        "jumuah-instituted": ["62:9", "62:10", "62:11"],
    }

    for commit_id, ayat_ids in existing_commits.items():
        commit_file = COMMITS_DIR / f"{commit_id}.json"
        if not commit_file.exists():
            print(f"  Commit not found: {commit_id}")
            continue

        # Update commit with ayat_ids
        with open(commit_file, 'r', encoding='utf-8') as f:
            commit = json.load(f)

        commit['ayat_ids'] = ayat_ids
        commit['updated_at'] = datetime.now().isoformat()

        with open(commit_file, 'w', encoding='utf-8') as f:
            json.dump(commit, f, ensure_ascii=False, indent=2)

        # Link ayat back
        linked = 0
        for ayah_id in ayat_ids:
            if update_ayah_with_commit(ayah_id, commit_id):
                linked += 1

        print(f"  {commit_id}: linked {linked} ayat")

def create_naskh_commits():
    """Create commits for naskh (abrogation) ruling tracks."""
    print("\n" + "="*60)
    print("Creating naskh-related commits...")
    print("="*60)

    ruling_tracks_dir = NASKH_DIR / "ruling_tracks"
    if not ruling_tracks_dir.exists():
        print("  No ruling tracks directory found")
        return

    for track_file in ruling_tracks_dir.glob("*.json"):
        print(f"\nProcessing ruling track: {track_file.name}")

        with open(track_file, 'r', encoding='utf-8') as f:
            track = json.load(f)

        # Create a commit for each stage
        stages = track.get('stages', [])
        prev_commit = None

        for stage in stages:
            stage_num = stage.get('stage', 0)
            ayah_id = stage.get('ayah_id', '')

            if not ayah_id:
                continue

            commit_id = f"{track.get('id', 'unknown')}-stage-{stage_num}"

            commit = {
                "id": commit_id,
                "parent_ids": [prev_commit] if prev_commit else ["muhammad-v1-merge"],
                "branch_id": "main",

                "title": f"{track.get('topic', '')} - Stage {stage_num}",
                "description": stage.get('ruling_state', ''),

                "authorized": True,
                "change_type": "amendment" if stage_num > 1 else "addition",
                "category": "fiqh",

                "prophet": "Muhammad",
                "revelation_source": "quran",

                "ayat_ids": parse_ayah_ids([ayah_id]),

                "affects": {
                    "topic": track.get('topic', ''),
                    "previous_state": stages[stage_num-2].get('ruling_state', '') if stage_num > 1 else "",
                    "new_state": stage.get('ruling_state', '')
                },

                "source_ids": [f"quran:{ayah_id}"],
                "ruling_track_id": track.get('id'),
                "stage_number": stage_num,

                "created_at": datetime.now().isoformat(),
                "updated_at": datetime.now().isoformat(),
                "status": "complete"
            }

            # If final stage, mark as abrogation of previous
            if stage_num == len(stages):
                commit["change_type"] = "abrogation"
                if stage_num > 1:
                    commit["abrogates"] = {
                        "commit_id": f"{track.get('id', 'unknown')}-stage-{stage_num-1}",
                        "reason": "Final ruling supersedes previous stages"
                    }

            # Save commit
            commit_file = COMMITS_DIR / f"{commit_id}.json"
            with open(commit_file, 'w', encoding='utf-8') as f:
                json.dump(commit, f, ensure_ascii=False, indent=2)

            # Link ayat
            for aid in parse_ayah_ids([ayah_id]):
                update_ayah_with_commit(aid, commit_id)

            print(f"  Created: {commit_id}")
            prev_commit = commit_id

def main():
    print("="*60)
    print("Creating Commits from Revelation Events")
    print("="*60)

    # Ensure directories exist
    COMMITS_DIR.mkdir(parents=True, exist_ok=True)

    # 1. Update existing commits with ayat links
    update_existing_commits()

    # 2. Create commits from naskh ruling tracks
    create_naskh_commits()

    # 3. Process revelation event files
    print("\n" + "="*60)
    print("Processing revelation event files...")
    print("="*60)

    if not EVENTS_DIR.exists():
        print("Events directory not found!")
        return

    parent_id = "muhammad-v1-merge"  # Starting parent for Muhammad's era

    # Priority events that should become commits
    priority_events = [
        "first_revelation.json",
        "qibla_change.json",
        "battle_badr.json",
        "battle_uhud.json",
        "hijab_revelation.json",
        "ifk_incident.json",
        "battle_khandaq.json",
        "hudaybiyyah.json",
        "conquest_makkah.json",
        "last_revelations.json",
    ]

    for event_name in priority_events:
        event_file = EVENTS_DIR / event_name
        if event_file.exists():
            commit_id, parent_id = process_event_file(event_file, parent_id)

    # Process remaining events
    for event_file in sorted(EVENTS_DIR.glob("*.json")):
        if event_file.name not in priority_events:
            commit_id, parent_id = process_event_file(event_file, parent_id)

    print("\n" + "="*60)
    print("Complete!")
    print("="*60)

if __name__ == "__main__":
    main()
