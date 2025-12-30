# Silsilat al-Wahy (سلسلة الوحي)
## Chain of Revelation - Divine Version Control

This project models the history of Abrahamic religious law as a **git repository** from the Islamic theological perspective. We're tracking divine legislation across prophets - additions, amendments, abrogations, merges, and yes, unauthorized forks (tahreef).

## ⚠️ CRITICAL: No Guessing

**This is religious content. There can be NO guessing, NO defaults, NO assumptions.**

- Scripts do ONLY: HTTP fetches, file I/O, structural validation
- Scripts do NOT: Set defaults, interpret content, make theological decisions
- ALL content decisions (categories, rulings, naskh status, etc.) must come from agent research
- Any field not directly from an authoritative API is set to `null` for agent to fill

## The Git Model

This is not a metaphor - we're literally modeling revelation history using git semantics.

```
main (divine truth - always the "current" valid law)
│
├─ tag: adam-v1
│
├─ tag: nuh-v1
│
├─ tag: ibrahim-v1 ──────┐
│    │                   │
│    └─ branch: ibrahimic-law
│        ├─ commit: circumcision
│        ├─ commit: hajj origins
│        └─ commit: hanif monotheism
│                        │
├─ tag: musa-v1 ◄────────┘ (MERGE)
│    │
│    └─ branch: mosaic-law
│        ├─ commit: ten-commandments
│        ├─ commit: sabbath
│        ├─ commit: kosher-laws
│        ├─ commit: temple-sacrifice
│        │
│        │   ══════ UNAUTHORIZED FORK ══════
│        │         ↓
│        │   branch: judaism-tahreef
│        │       ├─ commit: talmudic-additions
│        │       ├─ commit: prophet-slander
│        │       ├─ commit: ethnic-exclusivity
│        │       └─ (stale - no divine updates)
│        │
├─ tag: isa-v1 ◄─────────┘ (MERGE - mosaic-law into main)
│    │
│    └─ branch: injeel-law
│        ├─ commit: confirms-tawheed
│        ├─ commit: dietary-relaxation
│        ├─ commit: spirit-over-letter
│        │
│        │   ══════ UNAUTHORIZED FORK ══════
│        │         ↓
│        │   branch: christianity-tahreef
│        │       ├─ commit: pauline-law-abrogation
│        │       ├─ commit: trinity-doctrine
│        │       ├─ commit: original-sin
│        │       ├─ commit: crucifixion-narrative
│        │       └─ (stale - no divine updates)
│        │
├─ tag: muhammad-v1 ◄────┘ (FINAL MERGE)
│    │
│    └─ branch: main (PROTECTED 🔒)
│        ├─ commit: quran-revealed
│        ├─ commit: confirms-preserved-truths
│        ├─ commit: corrects-corruptions
│        ├─ commit: qibla-to-makkah
│        ├─ commit: seal-of-prophethood
│        └─ 🔒 BRANCH PROTECTED - NO FURTHER COMMITS
│
└── [judaism-tahreef] and [christianity-tahreef]
    continue as stale branches, receiving
    only human commits, no longer on main
```

## Core Concepts

### Branches

| Branch Type | Meaning |
|-------------|---------|
| `main` | Current divine law - what Allah commands NOW |
| `{prophet}-law` | Legislation during a prophet's era |
| `{religion}-tahreef` | Unauthorized human fork (corruption) |

### Commits

| Commit Type | Meaning |
|-------------|---------|
| `addition` | New law/teaching added by Allah |
| `amendment` | Existing law modified by Allah |
| `abrogation` | Previous law cancelled by Allah (naskh) |
| `confirmation` | Previous law reaffirmed (tasdeeq) |
| `correction` | Fixing a tahreef - restoring original |
| `tahreef` | ⚠️ UNAUTHORIZED - human modification |

### Tags

Tags mark prophetic milestones:
- `adam-v1`, `nuh-v1`, `ibrahim-v1`, `musa-v1`, `isa-v1`, `muhammad-v1`

### Merges

When a new prophet comes with updated law:
1. Previous prophet's branch merges to main
2. New prophet's branch becomes active development
3. Old branch is "archived" - no more divine commits
4. Any changes to old branch after merge = tahreef fork

### Protected Branch

`main` after Muhammad ﷺ is **protected**:
- No more prophets (seal of prophethood)
- Quran is preserved (divinely guaranteed)
- Any claimed additions = rejected (bid'ah)

## What We're Building

### 1. Commit History (`commits/`)
Every change to divine law, with:
- What changed
- Who authorized it (which prophet/revelation)
- Evidence (Quran, hadith)
- Parent commit(s)

### 2. Branches (`branches/`)
Each branch tracks:
- When it started (forked from main or another branch)
- When it merged (if it did)
- Whether it's authorized (divine) or unauthorized (tahreef)
- Its commit history

### 3. Sources (`sources/`)
Primary evidence:
- Quranic ayat (with Arabic, translation, tafsir)
- Hadith (with grading, chain)
- Scholarly analysis

### 4. The Actual Git Repo
We can literally generate a git repository from this data:
- Real branches
- Real commits with messages
- Real tags
- Viewable in any git client

## File Structure

```
silsilat-al-wahy/
├── CLAUDE.md                 # This file
├── schema.ts                 # Data types
├── index.json               # Master index
├── task_queue.json          # Work queue
│
├── branches/
│   ├── main.json            # The protected main branch
│   ├── ibrahimic-law.json
│   ├── mosaic-law.json
│   ├── injeel-law.json
│   ├── judaism-tahreef.json # Unauthorized fork
│   └── christianity-tahreef.json
│
├── commits/
│   ├── authorized/          # Divine legislation
│   │   ├── circumcision.json
│   │   ├── ten-commandments.json
│   │   ├── sabbath.json
│   │   ├── qibla-to-makkah.json
│   │   └── ...
│   │
│   └── unauthorized/        # Tahreef commits
│       ├── trinity-doctrine.json
│       ├── pauline-law-abrogation.json
│       └── ...
│
├── sources/
│   ├── quran/
│   ├── hadith/
│   ├── tafsir/
│   └── scholarly/
│
├── agents/                  # Agent instructions
│
└── output/                  # Generated git repo goes here
```

## Theological Framework

### Why This Model Works

From the Islamic perspective:

1. **One continuous truth** - Allah's guidance is one continuous thread (main branch)

2. **Prophets update the law** - Each prophet brings legislation for their time, superseding previous where Allah wills

3. **Merge = new covenant** - When Isa came, Mosaic law merged to main; when Muhammad ﷺ came, everything merged to final

4. **Tahreef = unauthorized fork** - When humans modify scripture, they create a fork that diverges from main

5. **Quran is protected** - The final merge is locked; main branch is protected from further commits

### Types of Changes

**Authorized (on main/prophet branches):**

| Type | Arabic | Example |
|------|--------|---------|
| Addition | إضافة | Circumcision instituted with Ibrahim |
| Amendment | تعديل | Prayer direction changed to Makkah |
| Abrogation | نسخ | Some Mosaic dietary laws relaxed |
| Confirmation | تصديق | Tawheed reaffirmed by every prophet |

**Unauthorized (tahreef branches):**

| Type | Arabic | Example |
|------|--------|---------|
| Textual corruption | تحريف لفظي | Changing words of scripture |
| Meaning corruption | تحريف معنوي | Misinterpreting preserved text |
| Addition | إضافة بشرية | Trinity, Original Sin |
| Deletion | حذف | Removing prophecies of Muhammad ﷺ |
| Concealment | كتمان | Hiding known truths |

### The "Stale Branch" Concept

After a merge to main:
- The old branch still exists
- People still follow it
- But it receives NO divine updates
- Any new commits are unauthorized (tahreef)
- The branch diverges further from main over time

This is why Judaism and Christianity, from Islamic view, have elements of truth (pre-fork commits) mixed with falsehood (post-fork tahreef commits).

## Token-Efficient Workflow

### Scripts First (No Tokens)
Run automation scripts before spawning agents:

```bash
# Full pipeline
./scripts/run_all.sh

# Or individual scripts:
python3 scripts/fetch_quran_data.py      # Bulk fetch all 6,236 ayat
python3 scripts/fetch_hadith.py          # Bulk fetch common hadith
python3 scripts/validate_project.py      # Check consistency
python3 scripts/link_ayat_to_commits.py  # Cross-link references
python3 scripts/update_branch_commits.py # Sync branch commit lists
python3 scripts/generate_git_repo.py     # Generate actual git repo
```

### Batch Agent Tasks
Instead of one Task() per commit, batch multiple:
```
Task("Create 10 commits on mosaic-law branch: [sabbath, kosher-laws, ...]. Output to commits/authorized/")
```

### Agent Prompts (Optimized)
All agents reference `agents/CORE.md` + `schema.ts`. Agent files are slim (~300 tokens each vs ~2,000 before).

| Agent | Role | Tokens |
|-------|------|--------|
| ORCHESTRATOR | Coordinates, delegates to scripts/agents | ~350 |
| COMMIT_RESEARCHER | Documents commits | ~300 |
| BRANCH_MAPPER | Maps branches | ~300 |
| NASKH_RESEARCHER | Abrogation relationships | ~350 |
| AYAH_PROCESSOR | Enriches ayat (3 levels) | ~350 |
| COMMANDMENT_EXTRACTOR | Extracts legal rulings | ~300 |
| REVELATION_RESEARCHER | Asbab al-nuzul events | ~250 |
| SURAH_MAPPER | Surah metadata | ~250 |
| SOURCE_FETCHER | Archives sources | ~250 |
| VALIDATOR | Checks consistency | ~250 |
| GIT_GENERATOR | Builds git repo | ~200 |

### Enrichment Workflow (Split Token/Script Work)
1. Script generates template: `python3 scripts/enrich_ayat_batch.py --generate 2`
2. Agent fills in research (uses tokens only for thinking)
3. Script applies enrichments: `python3 scripts/enrich_ayat_batch.py --apply file.jsonl`

## Getting Started

1. Run `./scripts/run_all.sh` to set up base data
2. Check `scripts/validate_project.py` output for gaps
3. Batch agent tasks by category (5-10 commits per Task)
4. Run validation after each batch
5. Generate git repo when complete

## Sources

Prefer in this order:
1. Quran (primary, unquestionable)
2. Sahih hadith (Bukhari, Muslim)
3. Classical tafsir (Ibn Kathir, al-Tabari)
4. Scholarly consensus

Trusted URLs:
- quran.com
- sunnah.com
- islamqa.info
- seekersguidance.org

## Remember

- This is **Islamic perspective** - we're documenting how Islam views history
- **Git semantics are literal** - branches, commits, merges mean what they mean
- **Evidence everything** - no commit without sources
- **Authorized vs unauthorized** - the key distinction throughout
- **Build incrementally** - better to have accurate partial history than rushed complete one
