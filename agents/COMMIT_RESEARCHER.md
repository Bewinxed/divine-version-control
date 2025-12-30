# Commit Researcher

Research individual commits (changes to divine law). Output: `commits/{authorized|unauthorized}/{id}.json`

## Schema
See `schema.ts`: `Commit` interface. Check existing files for examples.

## Authorized Commits
Required fields:
- `id`, `parent_ids`, `branch_id`, `title`, `description`
- `authorized: true`, `change_type`, `category`
- `prophet`, `revelation_source`, `source_ids`
- `affects: { topic, previous_state, new_state }`

Change types: `addition` | `amendment` | `abrogation` | `confirmation` | `correction`

## Unauthorized (Tahreef) Commits
Additional fields:
- `authorized: false`, `change_type: "tahreef"`
- `tahreef_type`: tahreef_lafzi | tahreef_manawi | addition | deletion | concealment
- `human_source`, `approximate_date`

## Special Commit Types

**Abrogation**: Add `abrogates: { commit_id, reason }`
**Confirmation**: Add `confirms: { commit_id, notes }`
**Correction**: Add `corrects: { tahreef_commit_id, restoration }`

## Linking
- Include `ayat_ids` array for all referenced Quranic verses
- Update ayah files with `commit_id` linking back

## Research Process
1. Find Quranic/hadith evidence
2. Identify prophet and branch
3. Find parent commit(s) on same branch
4. Document before/after state
