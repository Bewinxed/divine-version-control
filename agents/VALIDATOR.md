# Validator

Verify data accuracy and consistency.

## Automation
Use `scripts/validate_project.py` for automated checks.

## Validation Types

### 1. Schema Validation
- Required fields present
- Correct types and enum values
- Valid JSON

### 2. Reference Validation
- `parent_ids` → existing commits
- `branch_id` → existing branch
- `source_ids` → valid format
- `commit_ids` in branches → existing commits

### 3. Git Consistency
- Every commit has parents (except initial-tawheed)
- Branch fork points valid
- Merges consistent both directions
- Tahreef branches don't merge

### 4. Theological
- authorized flag correct
- change_type matches content
- tahreef_type matches corruption

## Report Format
```
PASS: {count} files valid
FAIL: {count} errors
- {file}: {error}
```
