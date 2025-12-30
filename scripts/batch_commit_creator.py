#!/usr/bin/env python3
"""
Batch Commit Creator

DETERMINISTIC ONLY - This script:
1. Reads fully-specified commit JSON from agent
2. Writes to files
3. Does NO interpretation, NO defaults

ALL fields must be provided by the agent. Script fails if required fields missing.

Usage:
  python3 scripts/batch_commit_creator.py < commits_input.jsonl

Input format (one complete JSON per line - agent provides ALL values):
{"id": "...", "parent_ids": [...], "branch_id": "...", "title": "...", "description": "...", "authorized": true, "change_type": "...", "category": "...", "prophet": "...", "affects": {"topic": "...", "previous_state": "...", "new_state": "..."}, "source_ids": [...]}
"""

import json
import sys
from pathlib import Path
from datetime import datetime

OUTPUT_DIR = Path(__file__).parent.parent / "commits"

# These fields MUST be provided by agent - no defaults
REQUIRED_FIELDS = [
    'id',
    'parent_ids',
    'branch_id',
    'title',
    'description',
    'authorized',
    'change_type',
    'category',
    'affects',
    'source_ids'
]

REQUIRED_AFFECTS_FIELDS = ['topic', 'previous_state', 'new_state']

def validate_commit(spec):
    """Validate that agent provided all required fields."""
    errors = []

    for field in REQUIRED_FIELDS:
        if field not in spec or spec[field] is None:
            errors.append(f"Missing required field: {field}")

    if 'affects' in spec and spec['affects']:
        for field in REQUIRED_AFFECTS_FIELDS:
            if field not in spec['affects'] or spec['affects'][field] is None:
                errors.append(f"Missing required affects.{field}")

    return errors

def create_commit(spec):
    """Write commit to file - NO transformation, just file I/O."""
    # Add metadata
    spec["created_at"] = datetime.now().isoformat() + "Z"
    spec["updated_at"] = datetime.now().isoformat() + "Z"
    spec["status"] = "draft"

    return spec

def main():
    created = 0
    failed = 0

    for line in sys.stdin:
        line = line.strip()
        if not line or line.startswith('#'):
            continue

        try:
            spec = json.loads(line)
        except json.JSONDecodeError as e:
            print(f"ERROR: Invalid JSON: {line[:50]}... - {e}", file=sys.stderr)
            failed += 1
            continue

        # Validate - agent must provide everything
        errors = validate_commit(spec)
        if errors:
            print(f"ERROR: {spec.get('id', 'unknown')}: {', '.join(errors)}", file=sys.stderr)
            failed += 1
            continue

        commit = create_commit(spec)

        # Determine output directory
        subdir = "authorized" if spec['authorized'] else "unauthorized"
        output_dir = OUTPUT_DIR / subdir
        output_dir.mkdir(parents=True, exist_ok=True)

        filepath = output_dir / f"{commit['id']}.json"
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(commit, f, ensure_ascii=False, indent=2)

        print(f"Created: {filepath}")
        created += 1

    print(f"\nCreated: {created}, Failed: {failed}")

    if failed > 0:
        sys.exit(1)

if __name__ == "__main__":
    main()
