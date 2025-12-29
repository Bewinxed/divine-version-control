# Quick Start - Silsilat al-Wahy

## First Time Setup

Open this folder in Claude Code and say:

```
Read CLAUDE.md to understand the divine version control model.
Then read agents/ORCHESTRATOR.md for your instructions.
Check task_queue.json and start with the high-priority branch mapping tasks.
```

## Resuming Work

```
Read CLAUDE.md for context. Check index.json to see what exists
and task_queue.json for pending work. Continue where we left off.
```

## The Git Model (TL;DR)

```
main ────────────────────────────────────────────► (PROTECTED)
│
├── ibrahimic-law (merges) ──┐
│                            │
├── mosaic-law (merges) ─────┼──┐
│   │                        │  │
│   └─► judaism-tahreef      │  │  (never merges - stale)
│                            │  │
├── injeel-law (merges) ─────┼──┼──┐
│   │                        │  │  │
│   └─► christianity-tahreef │  │  │  (never merges - stale)
│                            │  │  │
└── [protected after final merge]
```

- **Authorized branches** = Prophetic eras (merge to main)
- **Unauthorized branches** = Tahreef forks (never merge)
- **main is protected** after Muhammad ﷺ

## Task Types

### Map a branch
```
Map the mosaic-law branch. Read agents/BRANCH_MAPPER.md first.
Document when it started, its commits, when it merged, and any forks.
```

### Research a commit
```
Research the Sabbath institution as an authorized commit on mosaic-law.
Read agents/COMMIT_RESEARCHER.md first. This is an ADDITION by Musa.
```

### Research a tahreef commit
```
Research the Trinity doctrine as an UNAUTHORIZED commit on christianity-tahreef.
Read agents/COMMIT_RESEARCHER.md first. This is TAHREEF (human addition).
```

### Fetch a source
```
Fetch Quran 2:79 with Arabic, translation, and archive it.
Read agents/SOURCE_FETCHER.md first.
```

### Generate the git repo
```
Generate an actual git repository from all our branches and commits.
Read agents/GIT_GENERATOR.md first. Output to output/repo/
```

## Build Order

1. **Branches first** - Map the structure
2. **Key commits** - On each branch
3. **Sources** - Fetch evidence as needed
4. **Validate** - Check consistency
5. **Generate** - Create real git repo

## The Goal

When done, you can run:

```bash
cd output/repo
git log --oneline --graph --all
```

And see the entire history of divine revelation as a git graph!

## Key Files

| File | Purpose |
|------|---------|
| `CLAUDE.md` | Full project explanation |
| `schema.ts` | Data structures |
| `index.json` | What exists |
| `task_queue.json` | What to do |
| `agents/*.md` | Agent instructions |
| `branches/*.json` | Branch definitions |
| `commits/**/*.json` | Individual commits |
| `sources/**/*.json` | Primary evidence |
