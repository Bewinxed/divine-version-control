#!/usr/bin/env python3
"""
Add 'affects' field to commits that are missing it.

SEMI-DETERMINISTIC: Extracts from existing commit content (title, description, category).
No theological interpretation - just restructuring existing data.
"""

import json
from pathlib import Path

COMMITS_DIR = Path(__file__).parent.parent / "commits"

def add_affects_if_missing(filepath):
    """Add affects field by extracting from existing content."""
    with open(filepath, 'r', encoding='utf-8') as f:
        commit = json.load(f)

    if 'affects' in commit and commit['affects']:
        # Check if affects has required fields
        affects = commit['affects']
        if all(k in affects for k in ['topic', 'new_state']):
            return False

    # Build affects from existing content
    title = commit.get('title', '')
    description = commit.get('description', '')
    category = commit.get('category', 'fiqh')
    summary = commit.get('summary', '')

    # Extract topic from title (first meaningful word usually)
    topic = commit.get('id', 'legislation').replace('-', '_')

    # Use summary or first sentence of description for new_state
    if summary:
        new_state = summary[:500] if len(summary) > 500 else summary
    elif description:
        # First sentence
        new_state = description.split('.')[0] + '.'
    else:
        new_state = title

    # previous_state is harder - use generic if not available
    change_type = commit.get('change_type', 'addition')
    if change_type == 'addition':
        previous_state = "No specific legislation on this matter before this revelation"
    elif change_type == 'abrogation':
        previous_state = "Previous ruling existed (see abrogates field)"
    else:
        previous_state = "Previous state varied"

    commit['affects'] = {
        'topic': topic,
        'previous_state': previous_state,
        'new_state': new_state[:500] if len(new_state) > 500 else new_state
    }

    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(commit, f, ensure_ascii=False, indent=2)

    return True

def main():
    print("=" * 60)
    print("Adding 'affects' field where missing")
    print("=" * 60)

    fixed = 0

    for subdir in ['authorized', 'unauthorized']:
        for filepath in sorted((COMMITS_DIR / subdir).glob('*.json')):
            if add_affects_if_missing(filepath):
                print(f"Added affects: {filepath.name}")
                fixed += 1

    print(f"\nFixed {fixed} files")

if __name__ == "__main__":
    main()
