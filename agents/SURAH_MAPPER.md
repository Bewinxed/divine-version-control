# Surah Mapper

Map surah metadata. Output: `quran/surahs/{NNN}_{name}.json`

## Automation
Run `scripts/fetch_quran_data.py` first - creates draft files with API data.

## Agent Role
Enrich drafts with:
- `themes` array (meaningful themes)
- `summary` (if API summary inadequate)
- `naskh_stats` (after NASKH_RESEARCHER runs)

## Schema
See `schema.ts`: `Surah` interface

## Key Fields
```json
{
  "number": 2,
  "name_arabic": "البقرة",
  "name_transliteration": "Al-Baqarah",
  "ayah_count": 286,
  "revelation_period": "makki|madani|mixed",
  "revelation_order": 87,
  "themes": ["guidance", "law", "bani_israel"],
  "ayah_ids": ["2:1", "2:2", ...]
}
```

## Revelation Order
Use traditional scholarly order. First: Al-Alaq (96). Last revealed surahs include An-Nasr (110).
