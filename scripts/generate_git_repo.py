#!/usr/bin/env python3
"""
Silsilat al-Wahy - Divine Version Control
Git Repository Generator

This script reads all commit JSON files and generates an actual git repository
from them, respecting parent relationships and chronological order.
"""

import json
import os
import subprocess
import shutil
from pathlib import Path
from collections import defaultdict
from typing import Dict, List, Set, Optional

# Paths
PROJECT_ROOT = Path(__file__).parent.parent
COMMITS_DIR = PROJECT_ROOT / "commits" / "authorized"
UNAUTHORIZED_DIR = PROJECT_ROOT / "commits" / "unauthorized"
OUTPUT_DIR = PROJECT_ROOT / "output" / "repo"
BRANCHES_DIR = PROJECT_ROOT / "branches"

def load_all_commits() -> Dict[str, dict]:
    """Load all commit JSON files."""
    commits = {}

    # Load authorized commits
    if COMMITS_DIR.exists():
        for f in COMMITS_DIR.glob("*.json"):
            try:
                with open(f) as fp:
                    data = json.load(fp)
                    commits[data["id"]] = data
                    commits[data["id"]]["_authorized"] = True
            except Exception as e:
                print(f"Warning: Could not load {f}: {e}")

    # Load unauthorized commits (tahreef)
    if UNAUTHORIZED_DIR.exists():
        for f in UNAUTHORIZED_DIR.glob("*.json"):
            try:
                with open(f) as fp:
                    data = json.load(fp)
                    commits[data["id"]] = data
                    commits[data["id"]]["_authorized"] = False
            except Exception as e:
                print(f"Warning: Could not load {f}: {e}")

    return commits


def topological_sort(commits: Dict[str, dict]) -> List[str]:
    """
    Sort commits topologically based on parent_ids.
    Returns list of commit IDs in order they should be created.
    """
    # Build dependency graph
    in_degree = defaultdict(int)
    children = defaultdict(list)

    all_ids = set(commits.keys())

    for commit_id, commit in commits.items():
        parent_ids = commit.get("parent_ids", [])
        # Only count parents that actually exist in our commits
        valid_parents = [p for p in parent_ids if p in all_ids]
        in_degree[commit_id] = len(valid_parents)
        for parent in valid_parents:
            children[parent].append(commit_id)

    # Find roots (commits with no parents or parents not in our set)
    queue = [cid for cid in all_ids if in_degree[cid] == 0]

    # Sort by some priority (early prophets first, then by stage number if exists)
    def sort_key(cid):
        commit = commits[cid]
        prophet_order = {
            "Adam": 0, "Nuh": 1, "Ibrahim": 2, "Ismail": 3,
            "Ishaq": 4, "Yaqub": 5, "Yusuf": 6, "Musa": 7,
            "Dawud": 8, "Sulayman": 9, "Isa": 10, "Muhammad": 11
        }
        prophet = commit.get("prophet", "Muhammad")
        order = prophet_order.get(prophet, 11)
        stage = commit.get("stage_number", 0)
        return (order, stage, cid)

    queue.sort(key=sort_key)
    result = []

    while queue:
        # Take the first item (already sorted)
        current = queue.pop(0)
        result.append(current)

        # Process children
        for child in children[current]:
            in_degree[child] -= 1
            if in_degree[child] == 0:
                queue.append(child)

        # Keep queue sorted
        queue.sort(key=sort_key)

    # Handle any cycles or orphans
    remaining = all_ids - set(result)
    if remaining:
        print(f"Warning: {len(remaining)} commits could not be ordered (possible cycles or missing parents)")
        for cid in remaining:
            commit = commits[cid]
            print(f"  - {cid}: parents={commit.get('parent_ids', [])}")
        result.extend(sorted(remaining, key=sort_key))

    return result


def run_git(args: List[str], cwd: Path) -> str:
    """Run a git command and return output."""
    result = subprocess.run(
        ["git"] + args,
        cwd=cwd,
        capture_output=True,
        text=True
    )
    if result.returncode != 0:
        print(f"Git error: {result.stderr}")
    return result.stdout.strip()


def init_repo():
    """Initialize the git repository."""
    if OUTPUT_DIR.exists():
        shutil.rmtree(OUTPUT_DIR)
    OUTPUT_DIR.mkdir(parents=True)

    run_git(["init"], OUTPUT_DIR)
    run_git(["config", "user.email", "revelation@divine.source"], OUTPUT_DIR)
    run_git(["config", "user.name", "Divine Revelation"], OUTPUT_DIR)

    # Create initial structure
    (OUTPUT_DIR / "sources").mkdir(exist_ok=True)


def get_branch_for_commit(commit: dict) -> str:
    """Determine which branch a commit belongs to."""
    branch_id = commit.get("branch_id", "main")

    # Map branch IDs to git branch names
    branch_map = {
        "main": "main",
        "ibrahimic-law": "ibrahimic-law",
        "mosaic-law": "mosaic-law",
        "injeel-law": "injeel-law",
        "judaism-tahreef": "judaism-tahreef",
        "christianity-tahreef": "christianity-tahreef"
    }

    return branch_map.get(branch_id, "main")


def create_commit(commit: dict, existing_branches: Set[str], commit_hashes: Dict[str, str]):
    """Create a single git commit from commit data."""
    commit_id = commit["id"]
    branch = get_branch_for_commit(commit)
    authorized = commit.get("_authorized", True)

    # Switch to or create branch
    if branch not in existing_branches:
        # Determine parent branch for fork
        parent_branch = "main"
        if branch == "mosaic-law":
            parent_branch = "main"  # After ibrahimic merge
        elif branch == "injeel-law":
            parent_branch = "main"  # After mosaic merge
        elif branch == "judaism-tahreef":
            parent_branch = "mosaic-law"
        elif branch == "christianity-tahreef":
            parent_branch = "injeel-law"
        elif branch == "ibrahimic-law":
            parent_branch = "main"

        # Make sure we're on parent branch first
        if parent_branch in existing_branches:
            run_git(["checkout", parent_branch], OUTPUT_DIR)

        run_git(["checkout", "-b", branch], OUTPUT_DIR)
        existing_branches.add(branch)
    else:
        run_git(["checkout", branch], OUTPUT_DIR)

    # Build state.json content
    state = {
        "commit_id": commit_id,
        "branch": branch,
        "type": commit.get("change_type", "addition"),
        "authorized": authorized,
        "prophet": commit.get("prophet", "Unknown"),
        "state": commit.get("description", commit.get("title", ""))[:200]
    }

    # Write state.json
    with open(OUTPUT_DIR / "state.json", "w") as f:
        json.dump(state, f, indent=2)

    # Build CURRENT_STATE.md
    state_md = generate_state_md(commit, authorized)
    with open(OUTPUT_DIR / "CURRENT_STATE.md", "w") as f:
        f.write(state_md)

    # Stage files
    run_git(["add", "."], OUTPUT_DIR)

    # Build commit message
    commit_msg = generate_commit_message(commit, authorized)

    # Create commit
    run_git(["commit", "-m", commit_msg], OUTPUT_DIR)

    # Get the hash
    commit_hash = run_git(["rev-parse", "HEAD"], OUTPUT_DIR)
    commit_hashes[commit_id] = commit_hash

    print(f"  Created: {commit_id} on {branch} ({commit_hash[:7]})")


def generate_state_md(commit: dict, authorized: bool) -> str:
    """Generate the CURRENT_STATE.md content."""
    lines = []

    if not authorized:
        lines.append("# ⚠️ UNAUTHORIZED BRANCH\n")
        lines.append(f"## Branch: {commit.get('branch_id', 'unknown')}")
        lines.append("## Status: TAHREEF (Corruption)\n")
        lines.append("### WARNING: This branch contains unauthorized human modifications\n")
    else:
        lines.append("# Divine Law State\n")
        lines.append(f"## Branch: {commit.get('branch_id', 'main')}")
        prophet = commit.get("prophet", "")
        if prophet:
            lines.append(f"## Prophet: {prophet}\n")

    lines.append(f"### {commit.get('title', commit['id'])}\n")

    description = commit.get("description", "")
    if description:
        lines.append(description[:500])
        if len(description) > 500:
            lines.append("...")
    lines.append("")

    # Add affects info
    affects = commit.get("affects", {})
    if affects:
        lines.append("### Change:")
        if affects.get("previous_state"):
            lines.append(f"**Previous:** {affects['previous_state']}")
        if affects.get("new_state"):
            lines.append(f"**New:** {affects['new_state']}")
        lines.append("")

    # Add ayat references
    ayat = commit.get("ayat_ids", [])
    if ayat:
        lines.append("### Quranic References:")
        for ayah in ayat[:10]:  # Limit to first 10
            lines.append(f"- {ayah}")
        lines.append("")

    lines.append("### Status")
    lines.append(f"- Authorized: {'✓' if authorized else '✗'}")
    if commit.get("prophet"):
        lines.append(f"- Prophet: {commit['prophet']}")

    return "\n".join(lines)


def generate_commit_message(commit: dict, authorized: bool) -> str:
    """Generate git commit message."""
    lines = []

    # Title
    if not authorized:
        lines.append(f"⚠️ TAHREEF: {commit.get('title', commit['id'])}")
    else:
        prophet = commit.get("prophet", "")
        if prophet:
            lines.append(f"{prophet}: {commit.get('title', commit['id'])}")
        else:
            lines.append(commit.get("title", commit["id"]))

    lines.append("")

    # Description
    description = commit.get("description", "")
    if description:
        # Wrap at 72 chars
        words = description.split()
        current_line = ""
        for word in words[:100]:  # Limit words
            if len(current_line) + len(word) + 1 > 72:
                lines.append(current_line)
                current_line = word
            else:
                current_line = f"{current_line} {word}".strip()
        if current_line:
            lines.append(current_line)
        lines.append("")

    # Metadata
    lines.append(f"Type: {commit.get('change_type', 'addition')}")
    lines.append(f"Category: {commit.get('category', 'fiqh')}")
    if commit.get("prophet"):
        lines.append(f"Prophet: {commit['prophet']}")
    lines.append(f"Branch: {commit.get('branch_id', 'main')}")
    lines.append(f"Authorized: {'✓' if authorized else '✗'}")
    lines.append("")

    # Sources
    ayat = commit.get("ayat_ids", [])
    source_ids = commit.get("source_ids", [])
    if ayat or source_ids:
        lines.append("Sources:")
        for ayah in ayat[:5]:
            lines.append(f"- Quran {ayah}")
        for src in source_ids[:5]:
            if not src.startswith("quran:"):
                lines.append(f"- {src}")

    # Abrogation info
    abrogates = commit.get("abrogates", {})
    if abrogates:
        lines.append("")
        lines.append(f"Abrogates: {abrogates.get('commit_id', 'previous ruling')}")
        if abrogates.get("reason"):
            lines.append(f"Reason: {abrogates['reason'][:100]}")

    return "\n".join(lines)


def create_tags(commits: Dict[str, dict], commit_hashes: Dict[str, str]):
    """Create git tags for prophet milestones."""
    prophet_tags = {
        "Adam": ("adam-v1", "initial-tawheed"),
        "Ibrahim": ("ibrahim-v1", "hajj-origins"),
        "Musa": ("musa-v1", "kosher-laws"),
        "Isa": ("isa-v1", "dietary-relaxation-isa"),
        "Muhammad": ("muhammad-v1", "seal-of-prophethood")
    }

    for prophet, (tag_name, commit_id) in prophet_tags.items():
        if commit_id in commit_hashes:
            tag_message = f"Prophet {prophet}\n\nMilestone in divine revelation history."
            run_git(["tag", "-a", tag_name, commit_hashes[commit_id], "-m", tag_message], OUTPUT_DIR)
            print(f"  Tagged: {tag_name} -> {commit_id}")


def handle_merges(existing_branches: Set[str]):
    """Handle branch merges."""
    merges = [
        ("ibrahimic-law", "main", "Merge: Ibrahimic Law into Main - Ibrahim's era complete"),
        ("mosaic-law", "main", "Merge: Mosaic Law into Main - Musa's era, Isa arrives"),
        ("injeel-law", "main", "Merge: Injeel Law into Main - Final era, Muhammad ﷺ")
    ]

    for source, target, message in merges:
        if source in existing_branches and target in existing_branches:
            run_git(["checkout", target], OUTPUT_DIR)
            result = run_git(["merge", source, "-m", message, "--no-ff"], OUTPUT_DIR)
            print(f"  Merged: {source} -> {target}")


def generate_final_protected_marker():
    """Add protected branch marker."""
    run_git(["checkout", "main"], OUTPUT_DIR)

    protected_md = """# ⚠️ PROTECTED BRANCH

## This branch is sealed after Prophet Muhammad ﷺ

No further commits are permitted.
The Quran is the final, preserved divine revelation.

> "Indeed, it is We who sent down the reminder (Quran),
> and indeed, We will be its guardian." (Quran 15:9)

Any claimed:
- New prophet → Rejected (false prophet)
- New revelation → Rejected (fabrication)
- New additions → Rejected (bid'ah)

The religion is COMPLETE.
"""

    with open(OUTPUT_DIR / "PROTECTED.md", "w") as f:
        f.write(protected_md)

    run_git(["add", "PROTECTED.md"], OUTPUT_DIR)
    # This will be part of seal-of-prophethood commit


def main():
    print("=== Silsilat al-Wahy - Divine Version Control ===")
    print("Generating Git Repository from Commit Data\n")

    # Load commits
    print("Loading commits...")
    commits = load_all_commits()
    print(f"  Loaded {len(commits)} commits\n")

    # Sort topologically
    print("Sorting commits by dependencies...")
    ordered_ids = topological_sort(commits)
    print(f"  Ordered {len(ordered_ids)} commits\n")

    # Initialize repo
    print("Initializing repository...")
    init_repo()
    print(f"  Created at: {OUTPUT_DIR}\n")

    # Track state
    existing_branches: Set[str] = {"main"}
    commit_hashes: Dict[str, str] = {}

    # Create commits
    print("Creating commits...")
    for commit_id in ordered_ids:
        commit = commits[commit_id]
        try:
            create_commit(commit, existing_branches, commit_hashes)
        except Exception as e:
            print(f"  Error creating {commit_id}: {e}")

    print("")

    # Handle merges (after all commits are created)
    print("Creating merges...")
    handle_merges(existing_branches)
    print("")

    # Create tags
    print("Creating tags...")
    create_tags(commits, commit_hashes)
    print("")

    # Final output
    print("=== Repository Generated Successfully ===")
    print(f"\nLocation: {OUTPUT_DIR}")
    print("\nBranches:")
    print(run_git(["branch", "-a"], OUTPUT_DIR))
    print("\nTags:")
    print(run_git(["tag", "-l"], OUTPUT_DIR))
    print(f"\nTotal commits: {len(commit_hashes)}")
    print("\nView history:")
    print(f"  cd {OUTPUT_DIR} && git log --oneline --graph --all")


if __name__ == "__main__":
    main()
