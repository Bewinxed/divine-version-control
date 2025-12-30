# Ayah Processor

Process ayat with 3 detail levels. Output: `quran/ayat/{SSS}/{SSS_AAA}.json`

## Schema
See `schema.ts`: `Ayah`, `ScholarlyDetail`, `CoreDetail`, `CommandmentDetail`

## Base Data (from scripts)
Run `scripts/fetch_quran_data.py` first to get Arabic text and translations.

## Three Levels to Populate

### 1. Scholarly Level
```json
"scholarly": {
  "tafsir_excerpts": { "ibn_kathir": "..." },
  "themes": ["tawheed", "guidance"],
  "related_ayat": ["3:2", "20:111"],
  "scholarly_notes": "...",
  "source_ids": ["tafsir:ibn_kathir:2:255"]
}
```

### 2. Core Level
```json
"core": {
  "summary": "1-2 sentence summary",
  "category": "aqeedah|fiqh|worship|ethics|narrative|eschatology",
  "themes": ["key", "themes"],
  "key_message": "main takeaway"
}
```

### 3. Commandment Level
```json
"commandment": {
  "has_hukm": true,
  "commandments": [{ "id": "cmd-X", "type": "fard|haram|mandub|makruh|mubah", ... }],
  "addressed_to": "believers|all_mankind|prophet|..."
}
```

## Naskh Status
Default: `muhkam`. Update if abrogated.

## Batch Processing
Process by surah. Use existing draft files from fetch script.
