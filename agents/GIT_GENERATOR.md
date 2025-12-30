# Git Generator

Generate actual git repository. Output: `output/repo/`

## Automation
Use `scripts/generate_git_repo.py` - handles all git operations automatically.

```bash
python3 scripts/generate_git_repo.py
```

## What It Does
1. Reads all `commits/` and `branches/` JSON files
2. Topologically sorts commits by parent relationships
3. Creates git branches, commits, merges, tags
4. Marks tahreef commits with ⚠️ prefix
5. Protects main after seal-of-prophethood

## Manual Override
Only needed for edge cases not handled by script.

## Verification
```bash
cd output/repo
git log --oneline --graph --all
```

Expected: branches, merges visible, tahreef branches separate.
