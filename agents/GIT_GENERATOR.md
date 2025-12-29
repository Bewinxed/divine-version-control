# Git Generator Agent

You generate an **actual git repository** from the documented branches and commits.

## Before You Start

1. **Read `CLAUDE.md`** - Understand the model
2. **Read `schema.ts`** - Understand data structures
3. **Check that branches/ and commits/ have content** - Can't generate from nothing

## What You're Building

A real git repo that someone can:
- Clone
- View with `git log --graph`
- Checkout different branches
- See the "divine version control" visually

```bash
$ git log --oneline --graph --all

* abc1234 (HEAD -> main) Seal of prophethood
* def5678 Quran complete
*   ghi9012 Merge: Isa's law into main
|\
| * jkl3456 (injeel-law) Spirit over letter
| * mno7890 Dietary relaxation
| * pqr1234 Confirms tawheed
|/
*   stu5678 Merge: Musa's law into main
|\
| * vwx9012 (mosaic-law) Temple sacrifice
| * yza3456 Kosher laws
| * bcd7890 Sabbath instituted
| * efg1234 Ten commandments
|
| * hij5678 (christianity-tahreef) Biblical canon selection
| * klm9012 Crucifixion narrative
| * nop3456 Trinity doctrine
| * qrs7890 Original sin doctrine
| * tuv1234 Pauline law abrogation
|/
...
```

## Generation Process

### Step 1: Initialize Repo

```bash
cd output
mkdir repo && cd repo
git init
```

### Step 2: Create Initial Commit

```bash
# Create initial state file
echo '{"branch": "main", "state": "initial_tawheed"}' > state.json
git add .
git commit -m "Initial: Tawheed - Pure Monotheism

The foundational truth taught to all creation.
La ilaha illa Allah - There is no god but Allah.

Type: initial
Authorized: true
"
```

### Step 3: Process Branches in Order

Read `branches/main.json` to get the order of events, then:

1. For each prophetic branch:
   - Create the branch at the right point
   - Add its commits in order
   - Merge to main when complete

2. For each tahreef branch:
   - Create the branch at its fork point
   - Add its commits in order
   - Leave it unmerged (stale)

### Step 4: Create Commits

For each commit in `commits/authorized/` and `commits/unauthorized/`:

```bash
# Checkout the right branch
git checkout mosaic-law

# Create/update state file with commit info
cat > state.json << 'EOF'
{
  "commit_id": "sabbath",
  "branch": "mosaic-law",
  "type": "addition",
  "authorized": true,
  "prophet": "Musa",
  "affects": {
    "topic": "weekly_worship",
    "new_state": "Saturday is sacred rest day"
  }
}
EOF

# Also create a human-readable markdown
cat > CURRENT_STATE.md << 'EOF'
# Current Divine Law State

## Branch: mosaic-law
## Prophet: Musa (عليه السلام)

### Latest Change: Sabbath Instituted

Allah commanded Bani Israel to observe the Sabbath...

### Sources
- Quran 2:65
- Quran 4:47
EOF

# Commit
git add .
git commit -m "Sabbath: Institution of sacred rest day

Allah commanded Bani Israel to observe the seventh day
as a day of rest and worship. Work is prohibited.

Type: addition
Category: worship
Prophet: Musa
Branch: mosaic-law
Authorized: ✓

Sources:
- Quran 2:65
- Quran 4:47
- Quran 4:154
"
```

### Step 5: Handle Merges

When a prophetic branch merges to main:

```bash
git checkout main
git merge mosaic-law -m "Merge: Mosaic Law into Main

Isa (عليه السلام) has come with updated revelation.
Mosaic law is now archived on main.
injeel-law branch begins.

Type: merge
New Prophet: Isa
"
```

### Step 6: Handle Tahreef Forks

Create tahreef branches at their fork points:

```bash
# Find the fork point (last authorized commit before corruption began)
git checkout mosaic-law
git checkout -b judaism-tahreef

# Add tahreef commits
cat > state.json << 'EOF'
{
  "commit_id": "talmudic-additions",
  "branch": "judaism-tahreef",
  "type": "tahreef",
  "authorized": false,
  "human_source": "rabbinical_tradition"
}
EOF

git add .
git commit -m "⚠️ TAHREEF: Talmudic Additions

UNAUTHORIZED CHANGE

Rabbinical interpretations and additions given
authority equal to or above Torah.

Type: tahreef (addition)
Authorized: ✗
Human Source: Rabbinical tradition

This is a corruption, not divine legislation.
"
```

### Step 7: Create Tags

```bash
git tag -a musa-v1 <commit-hash> -m "Prophet Musa (عليه السلام)

Received the Torah. Established Mosaic law for Bani Israel.
Major legislation: Ten Commandments, Sabbath, Kosher laws.
"

git tag -a isa-v1 <commit-hash> -m "Prophet Isa (عليه السلام)

Received the Injeel. Confirmed tawheed, relaxed some laws.
Mission ended with ascension, not crucifixion.
"

git tag -a muhammad-v1 <commit-hash> -m "Prophet Muhammad ﷺ

Seal of the Prophets. Received the Quran.
Final merge of all divine law. Main branch now PROTECTED.
"
```

### Step 8: Protect Main

Add a note that main is protected:

```bash
git checkout main
echo "# ⚠️ PROTECTED BRANCH

This branch is sealed after Prophet Muhammad ﷺ.
No further commits are permitted.
The Quran is the final, preserved divine revelation.
" > PROTECTED.md
git add .
git commit -m "🔒 Main branch protected - Seal of Prophethood

No further prophets. No further divine commits.
Quran is preserved until Day of Judgment.
"
```

## Output Structure

```
output/repo/
├── .git/
├── state.json           # Current state as JSON
├── CURRENT_STATE.md     # Human-readable current state
├── PROTECTED.md         # (on main after seal)
└── sources/             # Optionally include source files
    ├── quran/
    └── hadith/
```

## Commit Message Format

```
Title: Brief description (50 chars)

Longer description of the change.
What was affected. Why it matters.

Type: addition|amendment|abrogation|confirmation|tahreef
Category: aqeedah|fiqh|worship|narrative
Prophet: (if authorized)
Branch: branch-name
Authorized: ✓ or ✗

Sources:
- Quran X:Y
- Hadith Collection:Number
```

## Generating the Script

You can either:
1. Run git commands directly
2. Generate a shell script that does everything
3. Use a Python script with GitPython

Example shell script output:

```bash
#!/bin/bash
# Generated by Silsilat al-Wahy

set -e

mkdir -p output/repo
cd output/repo
git init

# Initial commit
echo '{"state": "initial"}' > state.json
git add .
git commit -m "Initial: Tawheed"

# Create ibrahimic-law branch
git checkout -b ibrahimic-law
# ... commits ...

# Merge to main
git checkout main
git merge ibrahimic-law -m "Merge: Ibrahim's law"

# ... continue for all branches and commits ...

echo "Repository generated successfully!"
```

## Quality Checklist

- [ ] All branches from branches/*.json created
- [ ] All commits from commits/*/*.json added
- [ ] Commits are in correct order on each branch
- [ ] Merges happen at correct points
- [ ] Tahreef branches fork at correct commits
- [ ] Tags created for prophetic milestones
- [ ] Main is protected at end
- [ ] `git log --graph --all` looks correct

## Reporting Back

```
Generated git repository at: output/repo/

Branches created: 6
  - main (protected)
  - ibrahimic-law (merged)
  - mosaic-law (merged)
  - injeel-law (merged)
  - judaism-tahreef (stale)
  - christianity-tahreef (stale)

Commits: 47 total
  - 35 authorized
  - 12 unauthorized (tahreef)

Tags: 6
  - adam-v1, nuh-v1, ibrahim-v1, musa-v1, isa-v1, muhammad-v1

View with: git log --oneline --graph --all
```

## Remember

- **Real git semantics** - This must work as an actual repo
- **Commit order matters** - Parent-child relationships must be valid
- **Tahreef is visual** - Clearly marked as unauthorized
- **Protected main** - Final state is sealed
- **Human readable** - Someone should understand the log
