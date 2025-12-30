#!/usr/bin/env python3
"""
Project Validator
Validates all JSON files for schema compliance and reference integrity.
Saves tokens by doing validation in scripts rather than agent analysis.
"""

import json
import os
from pathlib import Path
from collections import defaultdict

BASE_DIR = Path(__file__).parent.parent

def load_json(filepath):
    """Load JSON file."""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        return None

def get_all_commits():
    """Get all commit IDs."""
    commits = {}
    for subdir in ['authorized', 'unauthorized']:
        commit_dir = BASE_DIR / 'commits' / subdir
        if commit_dir.exists():
            for f in commit_dir.glob('*.json'):
                data = load_json(f)
                if data:
                    commits[data.get('id', f.stem)] = str(f)
    return commits

def get_all_branches():
    """Get all branch IDs."""
    branches = {}
    branch_dir = BASE_DIR / 'branches'
    if branch_dir.exists():
        for f in branch_dir.glob('*.json'):
            data = load_json(f)
            if data:
                branches[data.get('id', f.stem)] = str(f)
    return branches

def validate_commit(filepath, all_commits, all_branches):
    """Validate a single commit file."""
    errors = []
    warnings = []

    data = load_json(filepath)
    if not data:
        errors.append("Invalid JSON")
        return errors, warnings

    # Required fields
    required = ['id', 'branch_id', 'title', 'authorized', 'change_type']
    for field in required:
        if field not in data:
            errors.append(f"Missing required field: {field}")

    # Parent check (except initial)
    if data.get('id') != 'initial-tawheed':
        parent_ids = data.get('parent_ids', [])
        if not parent_ids:
            warnings.append("No parent_ids (orphan commit)")
        else:
            for pid in parent_ids:
                if pid not in all_commits:
                    errors.append(f"Parent '{pid}' does not exist")

    # Branch check
    branch_id = data.get('branch_id')
    if branch_id and branch_id not in all_branches:
        warnings.append(f"Branch '{branch_id}' not found in branches/")

    # Source IDs format
    for sid in data.get('source_ids', []):
        if not any(sid.startswith(p) for p in ['quran:', 'hadith:', 'tafsir:', 'scholarly:', 'historical:']):
            warnings.append(f"Unusual source_id format: {sid}")

    # Affects section
    if 'affects' not in data:
        warnings.append("Missing 'affects' section")
    elif 'new_state' not in data.get('affects', {}):
        warnings.append("Missing 'affects.new_state'")

    return errors, warnings

def validate_branch(filepath, all_commits):
    """Validate a single branch file."""
    errors = []
    warnings = []

    data = load_json(filepath)
    if not data:
        errors.append("Invalid JSON")
        return errors, warnings

    # Required fields
    required = ['id', 'name', 'authorized', 'branch_type']
    for field in required:
        if field not in data:
            errors.append(f"Missing required field: {field}")

    # Commit references
    for cid in data.get('commit_ids', []):
        if cid not in all_commits:
            warnings.append(f"Commit '{cid}' in commit_ids not found")

    # Tahreef shouldn't merge
    if data.get('branch_type') == 'tahreef' and data.get('merged_to'):
        errors.append("Tahreef branch should not have merged_to")

    return errors, warnings

def check_orphan_commits(all_commits, all_branches):
    """Find commits not referenced by any branch."""
    referenced = set()
    for branch_file in all_branches.values():
        data = load_json(branch_file)
        if data:
            referenced.update(data.get('commit_ids', []))

    orphans = set(all_commits.keys()) - referenced
    return orphans

def main():
    print("=" * 60)
    print("Project Validator")
    print("=" * 60)

    all_commits = get_all_commits()
    all_branches = get_all_branches()

    print(f"\nFound {len(all_commits)} commits, {len(all_branches)} branches")

    total_errors = 0
    total_warnings = 0
    results = []

    # Validate commits
    print("\n--- Validating Commits ---")
    for commit_id, filepath in all_commits.items():
        errors, warnings = validate_commit(filepath, all_commits, all_branches)
        if errors or warnings:
            results.append((filepath, errors, warnings))
        total_errors += len(errors)
        total_warnings += len(warnings)

    # Validate branches
    print("--- Validating Branches ---")
    for branch_id, filepath in all_branches.items():
        errors, warnings = validate_branch(filepath, all_commits)
        if errors or warnings:
            results.append((filepath, errors, warnings))
        total_errors += len(errors)
        total_warnings += len(warnings)

    # Check orphans
    orphans = check_orphan_commits(all_commits, all_branches)
    if orphans:
        print(f"\n--- Orphan Commits ({len(orphans)}) ---")
        for o in sorted(orphans)[:20]:  # Show first 20
            print(f"  - {o}")
        if len(orphans) > 20:
            print(f"  ... and {len(orphans) - 20} more")

    # Print results
    if results:
        print("\n--- Issues Found ---")
        for filepath, errors, warnings in results:
            rel_path = Path(filepath).relative_to(BASE_DIR)
            if errors:
                for e in errors:
                    print(f"ERROR: {rel_path}: {e}")
            if warnings:
                for w in warnings:
                    print(f"WARN:  {rel_path}: {w}")

    print("\n" + "=" * 60)
    print(f"SUMMARY: {total_errors} errors, {total_warnings} warnings, {len(orphans)} orphans")

    if total_errors == 0:
        print("STATUS: PASS (no blocking errors)")
    else:
        print("STATUS: FAIL (has blocking errors)")

    print("=" * 60)

    return total_errors

if __name__ == "__main__":
    exit(main())
