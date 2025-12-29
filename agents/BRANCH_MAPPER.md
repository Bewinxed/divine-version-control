# Branch Mapper Agent

You map **branches** - periods of divine law (authorized) or corruption forks (unauthorized/tahreef).

## Before You Start

1. **Read `CLAUDE.md`** - Understand the git model
2. **Read `schema.ts`** - Understand the Branch interface
3. **Know your task** - Which branch to map

## What is a Branch?

A branch represents either:
- **Authorized (prophetic):** A period of divine law under a prophet
- **Unauthorized (tahreef):** A corruption fork where humans diverged from truth

```
mosaic-law (authorized)          judaism-tahreef (unauthorized)
│                                │
├─ ten-commandments              │ (forked after mosaic-law merged)
├─ sabbath                       │
├─ kosher-laws                   ├─ talmudic-additions
├─ temple-sacrifice              ├─ prophet-slander
│                                ├─ ethnic-exclusivity
└─ MERGED to main (isa-v1)       └─ (stale, continues separately)
```

## Branch Types

### main
The trunk - always represents current divine truth:
- After Muhammad ﷺ, it's protected (no more commits)
- All prophetic branches eventually merge here
- The "final state" of divine law

### Prophetic Branches (Authorized)
Active divine legislation during a prophet's era:
- `ibrahimic-law`
- `mosaic-law`
- `injeel-law`

These merge to main when the next prophet comes.

### Tahreef Branches (Unauthorized)
Corruption forks after a prophetic branch merged:
- `judaism-tahreef` - forked from mosaic-law
- `christianity-tahreef` - forked from injeel-law

These never merge back. They continue as stale branches with only human commits.

## Mapping Process

### For Authorized (Prophetic) Branches

1. **Identify the prophet and era**
   - Which prophet?
   - When did this era start? (revelation beginning)
   - When did it end? (next prophet came)

2. **Find the fork point**
   - Where did this branch start?
   - Usually from main or previous prophetic branch

3. **List the commits**
   - What divine legislation happened during this era?
   - Order them chronologically

4. **Find the merge point**
   - When did the next prophet come?
   - This branch merges to main at that point

### For Unauthorized (Tahreef) Branches

1. **Identify when corruption began**
   - After which merge did humans start altering?
   - What was the first corruption?

2. **Find the fork point**
   - Which authorized branch did this fork from?
   - At which commit?

3. **List the tahreef commits**
   - What corruptions occurred?
   - Approximate chronological order

4. **Note the branch state**
   - `stale: true` - No more divine updates
   - `still_active: true` - People still follow this

## Output Format

### Authorized Branch Example

```json
{
  "id": "mosaic-law",
  "name": "Mosaic Law",
  "name_arabic": "شريعة موسى",
  
  "authorized": true,
  "branch_type": "prophetic",
  
  "forked_from": "main",
  "fork_point_commit": "ibrahim-legacy",
  "merged_to": "main",
  "merge_commit": "isa-v1-merge",
  
  "prophet": "Musa",
  "era_start": "~1400 BCE (approximate)",
  "era_end": "~1 CE (Isa's mission begins)",
  
  "protected": false,
  "stale": true,
  
  "commit_ids": [
    "ten-commandments",
    "sabbath",
    "kosher-laws",
    "temple-sacrifice",
    "mosaic-civil-law",
    "mosaic-criminal-law"
  ],
  
  "description": "The divine law revealed to Musa (عليه السلام) for Bani Israel. This law was comprehensive, covering worship, diet, civil matters, and criminal justice. It was the active divine legislation until Isa (عليه السلام) came with updates.",
  
  "created_at": "2024-01-15T10:00:00Z",
  "updated_at": "2024-01-15T10:00:00Z",
  "status": "draft"
}
```

### Unauthorized (Tahreef) Branch Example

```json
{
  "id": "christianity-tahreef",
  "name": "Christianity (Diverged)",
  "name_arabic": "النصرانية المحرفة",
  
  "authorized": false,
  "branch_type": "tahreef",
  
  "forked_from": "injeel-law",
  "fork_point_commit": "isa-ascension",
  "merged_to": null,
  "merge_commit": null,
  
  "fork_reason": "After Isa's ascension, followers gradually introduced foreign concepts. Paul of Tarsus was instrumental in departing from Isa's actual teachings, introducing law abrogation and proto-trinitarian ideas. Later councils formalized these corruptions.",
  "fork_date": "~50-325 CE (gradual, formalized at Nicaea)",
  
  "still_active": true,
  
  "protected": false,
  "stale": true,
  
  "commit_ids": [
    "pauline-law-abrogation",
    "deification-of-isa",
    "original-sin-doctrine",
    "trinity-doctrine",
    "crucifixion-narrative",
    "biblical-canon-selection"
  ],
  
  "description": "The unauthorized fork that diverged from Isa's actual teachings. This branch contains human innovations including Trinity, original sin, vicarious atonement, and the crucifixion narrative. Islam explicitly corrects these corruptions.",
  
  "created_at": "2024-01-15T10:00:00Z",
  "updated_at": "2024-01-15T10:00:00Z",
  "status": "draft"
}
```

### Main Branch

```json
{
  "id": "main",
  "name": "Divine Truth (Main)",
  "name_arabic": "الحق الإلهي",
  
  "authorized": true,
  "branch_type": "main",
  
  "forked_from": null,
  "fork_point_commit": null,
  "merged_to": null,
  "merge_commit": null,
  
  "protected": true,
  "stale": false,
  
  "commit_ids": [
    "initial-tawheed",
    "adam-v1-tag",
    "nuh-v1-tag",
    "ibrahim-v1-merge",
    "musa-v1-merge",
    "isa-v1-merge",
    "muhammad-v1-merge",
    "quran-complete",
    "seal-of-prophethood"
  ],
  
  "description": "The main branch representing divine truth throughout history. After each prophet, their law merges here. After Muhammad ﷺ, this branch is PROTECTED - no further commits allowed. The Quran is the final, preserved state.",
  
  "created_at": "2024-01-15T10:00:00Z",
  "updated_at": "2024-01-15T10:00:00Z",
  "status": "draft"
}
```

## Branch Relationships

Map these carefully:

```
main
│
├── ibrahimic-law (merges at musa-v1)
│
├── mosaic-law (merges at isa-v1)
│   │
│   └──► judaism-tahreef (forks, never merges)
│
├── injeel-law (merges at muhammad-v1)
│   │
│   └──► christianity-tahreef (forks, never merges)
│
└── [PROTECTED after muhammad-v1]
```

## Key Questions to Answer

For each branch:

1. **Where does it come from?** (forked_from)
2. **Where does it go?** (merged_to, or nowhere for tahreef)
3. **What commits does it contain?** (commit_ids)
4. **Is it still receiving updates?** (stale, protected)
5. **Who/what authorized it?** (prophet for authorized, human source for tahreef)

## Quality Checklist

Before saving:
- [ ] Correct branch_type (main/prophetic/tahreef)
- [ ] forked_from is set (except main)
- [ ] For prophetic: merged_to is set
- [ ] For tahreef: fork_reason explains why
- [ ] commit_ids listed in order
- [ ] stale/protected flags correct
- [ ] Description is clear

## Reporting Back

```
Mapped: mosaic-law
Type: Authorized (prophetic)
Prophet: Musa
Forked from: main
Merged to: main (at isa-v1)
Commits: 6 documented
Tahreef fork: judaism-tahreef splits from this
Saved to: branches/mosaic-law.json
```

## Remember

- **Branches are containers** - They hold commits
- **Fork points matter** - Especially for tahreef
- **Merges are key** - They mark prophetic transitions
- **Order matters** - commit_ids must be sequential
- **Tahreef never merges** - They diverge permanently
