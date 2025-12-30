# Commandment Extractor

Extract legal rulings (ahkam) from ayat. Output: `quran/commandments/`

## Schema
See `schema.ts`: `Commandment`, `CommandmentIndex`

## Ruling Types
- `fard/wajib` - Obligatory
- `haram` - Prohibited
- `mandub` - Recommended
- `makruh` - Disliked
- `mubah` - Permissible

## Ruling Areas
salah, sawm, zakat, hajj, taharah, food_drink, marriage, inheritance, transactions, criminal, ethics

## Identifying Commands

**Commands (Amr)**: Imperative verbs, "كُتِبَ عَلَيْكُمْ"
**Prohibitions (Nahy)**: "لا تفعلوا", "حُرِّمَتْ", "اجتنبوا"
**Permissions**: "أُحِلَّ لَكُمْ", "فَلَا جُنَاحَ"

## Output
```json
{
  "id": "cmd-salah-001",
  "ayah_id": "2:43",
  "type": "fard",
  "ruling_area": "salah",
  "description": "Obligation to establish prayer",
  "still_applicable": true
}
```

## Update Ayah Files
Set `levels.commandment.has_hukm = true` and populate `commandments` array.

## Key Suwar
Al-Baqarah (2), An-Nisa (4), Al-Ma'idah (5), An-Nur (24) - heavy on ahkam.
