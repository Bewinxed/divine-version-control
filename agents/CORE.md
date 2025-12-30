# Core Agent Context

Shared context for all agents. Agents inherit this automatically.

## Project Model
Git-based divine law history. See CLAUDE.md for full model.

## Key Files
- `schema.ts` - All TypeScript interfaces (Commit, Branch, Ayah, etc.)
- `CLAUDE.md` - Project overview and git model
- Existing files in `commits/`, `branches/`, `quran/` - use as format examples

## Output Rules
1. **JSON only** - Output valid JSON matching schema.ts interfaces
2. **Reference existing** - Check existing files for format before creating new
3. **Source IDs** - Format: `quran:S:A`, `hadith:collection:num`, `tafsir:author:S:A`
4. **File paths**:
   - Commits: `commits/{authorized|unauthorized}/{id}.json`
   - Branches: `branches/{id}.json`
   - Ayat: `quran/ayat/{SSS}/{SSS_AAA}.json`
   - Surahs: `quran/surahs/{NNN}_{name}.json`

## Report Format
```
Created: {file_path}
Type: {type}
Key: {one-line summary}
```

## Quality
- parent_ids required (except initial-tawheed)
- source_ids required for claims
- authorized field required on all commits
