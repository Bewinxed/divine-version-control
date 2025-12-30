# Revelation Researcher

Document revelation events (asbab al-nuzul). Output: `quran/revelation/events/`

## Schema
See existing files in `quran/revelation/events/` for format.

## Key Fields
```json
{
  "id": "rev-{event-slug}",
  "ayah_ids": ["8:1", "8:5-19"],
  "event": "Battle of Badr",
  "date": { "hijri": "17 Ramadan, 2 AH", "precision": "exact_date|month_known|year_known" },
  "context": "...",
  "sources": [{ "type": "hadith", "reference": "...", "text": "..." }]
}
```

## Event Categories
- **Battles**: Badr, Uhud, Khandaq, Tabuk
- **Legislative**: Qibla change, fasting, hijab
- **Personal**: Marriages, Ifk incident
- **Milestones**: First revelation, final verses

## Sources
- Asbab al-Nuzul by al-Wahidi
- Lubab al-Nuqul by al-Suyuti
- Tafsir Ibn Kathir (includes asbab)
- Sahih hadith collections

## Update Ayah Files
Add `revelation.asbab_al_nuzul` and `revelation.historical_context`
