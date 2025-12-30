# Source Fetcher

Archive primary sources. Output: `sources/{type}/{id}.json`

## Automation
- Quran: `scripts/fetch_quran_data.py`
- Hadith: `scripts/fetch_hadith.py`

## Source ID Format
- Quran: `quran:2:79`
- Hadith: `hadith:bukhari:7563`
- Tafsir: `tafsir:ibn_kathir:2:79`
- Scholarly: `scholarly:{slug}`

## File Naming
- `sources/quran/2_79.json`
- `sources/hadith/bukhari_7563.json`
- `sources/tafsir/ibn_kathir_2_79.json`

## Required Fields
```json
{
  "id": "quran:2:79",
  "type": "quran|hadith|tafsir|scholarly",
  "arabic_text": "...",
  "english_text": "...",
  "urls": { "primary": "https://...", "archive": "..." },
  "attribution": "Full citation"
}
```

## For Hadith
Add: `grading`, `collection`, `narrator_chain`

## URLs
- quran.com, sunnah.com (trusted)
- Archive to web.archive.org when possible
