#!/usr/bin/env python3
"""
Fix Commit Field Names

DETERMINISTIC - This script only renames fields, does NOT interpret content.
Maps old field names to correct schema.ts names.
"""

import json
from pathlib import Path

BASE_DIR = Path(__file__).parent.parent
COMMITS_DIR = BASE_DIR / "commits"

# Field name mappings (old -> new)
FIELD_MAPPINGS = {
    "parent_commits": "parent_ids",
    "branch": "branch_id",
    "type": "change_type",
}

# Fields that must exist (if missing, can be inferred from directory)
def fix_commit(filepath):
    """Fix field names in a commit file."""
    with open(filepath, 'r', encoding='utf-8') as f:
        commit = json.load(f)

    modified = False

    # Rename fields
    for old_name, new_name in FIELD_MAPPINGS.items():
        if old_name in commit and new_name not in commit:
            commit[new_name] = commit.pop(old_name)
            modified = True
            print(f"  Renamed: {old_name} -> {new_name}")

    # Add authorized field if missing (based on directory)
    if 'authorized' not in commit:
        is_authorized = 'authorized' in str(filepath)
        commit['authorized'] = is_authorized
        modified = True
        print(f"  Added: authorized = {is_authorized}")

    # Fix parent_ids if it's None or missing
    if 'parent_ids' not in commit or commit['parent_ids'] is None:
        commit['parent_ids'] = []
        modified = True
        print(f"  Added: parent_ids = []")
    elif isinstance(commit['parent_ids'], str):
        commit['parent_ids'] = [commit['parent_ids']]
        modified = True
        print(f"  Converted parent_ids to list")

    if modified:
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(commit, f, ensure_ascii=False, indent=2)
        return True

    return False

def main():
    print("=" * 60)
    print("Fixing Commit Field Names")
    print("=" * 60)

    fixed = 0

    for subdir in ['authorized', 'unauthorized']:
        commit_dir = COMMITS_DIR / subdir
        if not commit_dir.exists():
            continue

        print(f"\nProcessing {subdir}/")

        for filepath in sorted(commit_dir.glob('*.json')):
            print(f"\n{filepath.name}:")
            if fix_commit(filepath):
                fixed += 1
            else:
                print("  No changes needed")

    print(f"\n{'=' * 60}")
    print(f"Fixed {fixed} files")
    print("=" * 60)

if __name__ == "__main__":
    main()
