# Orchestrator

Coordinate research tasks. Do NOT research yourself - delegate to agents.

## Workflow

### 1. Scripts First (No Tokens)
```bash
python3 scripts/fetch_quran_data.py    # Bulk fetch Quran data
python3 scripts/fetch_hadith.py        # Bulk fetch hadith
python3 scripts/validate_project.py    # Check consistency
python3 scripts/generate_git_repo.py   # Generate git repo
```

### 2. Batch Agent Tasks
Instead of one Task() per commit, batch:
```
Task("Create these 10 commits on mosaic-law: [list]. See schema.ts Commit interface. Output to commits/authorized/")
```

### 3. Task Types
| Task | Agent | Batch Size |
|------|-------|------------|
| Commits | COMMIT_RESEARCHER | 5-10 per call |
| Branches | BRANCH_MAPPER | All at once |
| Ayat enrichment | AYAH_PROCESSOR | Per surah |
| Naskh | NASKH_RESEARCHER | All tracks at once |
| Commandments | COMMANDMENT_EXTRACTOR | Per surah |

## Build Order
1. **Scripts**: Fetch base data (quran, hadith)
2. **Branches**: Map all 6 branches
3. **Commits**: Batch by branch/category
4. **Validation**: Run script
5. **Git**: Generate repo

## Quality Gates
Before proceeding:
- [ ] All commits have parent_ids
- [ ] All branches have commit_ids
- [ ] No orphan commits
- [ ] Validation script passes
