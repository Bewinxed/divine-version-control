# Branch Mapper

Map branches (divine law periods or tahreef forks). Output: `branches/{id}.json`

## Schema
See `schema.ts`: `Branch` interface.

## Branch Types

| Type | Example | Key Fields |
|------|---------|------------|
| main | main | protected=true after Muhammad |
| prophetic | mosaic-law | prophet, era_start, era_end, merged_to |
| tahreef | judaism-tahreef | fork_reason, fork_date, still_active=true |

## Required Fields
- `id`, `name`, `authorized`, `branch_type`
- `forked_from` (except main)
- `commit_ids` (ordered list)
- `stale`, `protected`

## Prophetic Branch
```
forked_from: "main" or previous branch
merged_to: "main"
merge_commit: "{prophet}-v1-merge"
```

## Tahreef Branch
```
forked_from: authorized branch it corrupted
fork_point_commit: last valid commit before corruption
merged_to: null (never merges)
stale: true
```

## Relationships
```
main ← ibrahimic-law (merges at musa-v1)
     ← mosaic-law (merges at isa-v1) → judaism-tahreef (forks)
     ← injeel-law (merges at muhammad-v1) → christianity-tahreef (forks)
```
