#!/usr/bin/env python3
"""
Update Branch Commit Lists
Scans all commits and updates each branch's commit_ids array based on
which commits reference that branch.

Saves tokens by automating branch maintenance.
"""

import json
from pathlib import Path
from collections import defaultdict

BASE_DIR = Path(__file__).parent.parent
COMMITS_DIR = BASE_DIR / "commits"
BRANCHES_DIR = BASE_DIR / "branches"

def load_json(filepath):
    """Load JSON file."""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    except:
        return None

def save_json(filepath, data):
    """Save JSON file."""
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def get_all_commits():
    """Get all commits grouped by branch."""
    branch_commits = defaultdict(list)
    commit_parents = {}

    for subdir in ['authorized', 'unauthorized']:
        commit_dir = COMMITS_DIR / subdir
        if not commit_dir.exists():
            continue

        for filepath in commit_dir.glob('*.json'):
            commit = load_json(filepath)
            if not commit:
                continue

            commit_id = commit.get('id', filepath.stem)
            branch_id = commit.get('branch_id')

            if branch_id:
                branch_commits[branch_id].append(commit_id)
                commit_parents[commit_id] = commit.get('parent_ids', [])

    return branch_commits, commit_parents

def topological_sort_commits(commits, parents):
    """Sort commits in topological order (parents before children)."""
    # Filter to only commits in this list
    commit_set = set(commits)

    # Build dependency graph
    in_degree = {c: 0 for c in commits}
    children = defaultdict(list)

    for commit_id in commits:
        for parent in parents.get(commit_id, []):
            if parent in commit_set:
                in_degree[commit_id] += 1
                children[parent].append(commit_id)

    # Kahn's algorithm
    result = []
    queue = [c for c in commits if in_degree[c] == 0]

    while queue:
        queue.sort()  # Deterministic order
        current = queue.pop(0)
        result.append(current)

        for child in children[current]:
            in_degree[child] -= 1
            if in_degree[child] == 0:
                queue.append(child)

    # Add any remaining (cycles or orphans)
    remaining = [c for c in commits if c not in result]
    result.extend(sorted(remaining))

    return result

def main():
    print("=" * 60)
    print("Updating Branch Commit Lists")
    print("=" * 60)

    branch_commits, commit_parents = get_all_commits()

    print(f"Found commits for {len(branch_commits)} branches")

    updated = 0

    for branch_file in BRANCHES_DIR.glob('*.json'):
        branch = load_json(branch_file)
        if not branch:
            continue

        branch_id = branch.get('id', branch_file.stem)
        commits = branch_commits.get(branch_id, [])

        if not commits:
            print(f"  {branch_id}: no commits found")
            continue

        # Sort commits topologically
        sorted_commits = topological_sort_commits(commits, commit_parents)

        # Update if different
        current = branch.get('commit_ids', [])
        if set(current) != set(sorted_commits) or current != sorted_commits:
            branch['commit_ids'] = sorted_commits
            save_json(branch_file, branch)
            print(f"  {branch_id}: updated ({len(sorted_commits)} commits)")
            updated += 1
        else:
            print(f"  {branch_id}: unchanged ({len(sorted_commits)} commits)")

    print(f"\nUpdated {updated} branch files")
    print("=" * 60)

if __name__ == "__main__":
    main()
