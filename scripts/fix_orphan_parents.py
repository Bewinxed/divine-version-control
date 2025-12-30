#!/usr/bin/env python3
"""
Fix orphan commits by assigning appropriate parent_ids.

SEMI-DETERMINISTIC: Uses category and prophet to determine logical parent.
"""

import json
from pathlib import Path

COMMITS_DIR = Path(__file__).parent.parent / "commits" / "authorized"

# Logical parent mappings based on category/topic
PARENT_MAPPINGS = {
    # These are root commits - should have no parent
    "initial-tawheed": [],

    # Financial/commercial law - all from Muhammad era, chain from muhammad-v1-merge
    "waqf-endowment": ["zakat-obligatory"],  # Related to charity/endowments
    "ijarah-leasing": ["trade-commerce-ethics"],  # Commercial contracts
    "bay-salam": ["trade-commerce-ethics"],  # Trade contracts
    "bay-conditions": ["trade-commerce-ethics"],  # Trade conditions
    "rahn-collateral": ["trade-commerce-ethics"],  # Collateral in trade
    "kafalah-guarantee": ["trade-commerce-ethics"],  # Guarantees in trade
    "musharakah-partnership": ["trade-commerce-ethics"],  # Business partnerships
    "mudarabah-partnership": ["trade-commerce-ethics"],  # Investment partnerships

    # Family law
    "inheritance-legislation": ["seal-of-prophethood"],  # Core legislation
    "marriage-legislation": ["seal-of-prophethood"],  # Core legislation
}

def fix_orphan_parents():
    """Fix commits with empty parent_ids."""
    fixed = 0

    for filepath in COMMITS_DIR.glob('*.json'):
        with open(filepath, 'r', encoding='utf-8') as f:
            commit = json.load(f)

        commit_id = commit.get('id', filepath.stem)
        parent_ids = commit.get('parent_ids', [])

        # Skip if already has parents
        if parent_ids and parent_ids != []:
            continue

        # Check if we have a mapping for this commit
        if commit_id in PARENT_MAPPINGS:
            new_parents = PARENT_MAPPINGS[commit_id]
            commit['parent_ids'] = new_parents

            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(commit, f, ensure_ascii=False, indent=2)

            if new_parents:
                print(f"Fixed: {commit_id} -> parent: {new_parents}")
                fixed += 1
            else:
                print(f"Kept as root: {commit_id}")

    return fixed

def main():
    print("=" * 60)
    print("Fixing Orphan Commit Parents")
    print("=" * 60)

    fixed = fix_orphan_parents()

    print(f"\nFixed {fixed} commits")

if __name__ == "__main__":
    main()
