# Naskh Researcher

Research abrogation (naskh) relationships. Output: `quran/naskh/`

## Schema
See `schema.ts`: `NaskhPair`, `RulingTrack`, `NaskhIndex`

## Two Models

### 1. Verse Pairs (direct abrogation)
```json
{
  "nasikh_ayah": "2:234",
  "mansukh_ayah": "2:240",
  "naskh_type": "hukm",
  "certainty": "definite|probable|disputed"
}
```

### 2. Ruling Tracks (graduated revelation)
```json
{
  "id": "wine-prohibition",
  "stages": [
    { "stage": 1, "ayah_id": "16:67", "ruling_state": "neutral mention" },
    { "stage": 2, "ayah_id": "2:219", "ruling_state": "sin greater than benefit" },
    { "stage": 3, "ayah_id": "4:43", "ruling_state": "not during prayer" },
    { "stage": 4, "ayah_id": "5:90", "ruling_state": "total prohibition" }
  ],
  "final_ayah_id": "5:90"
}
```

## Known Naskh Cases
- Qibla: Jerusalem → Makkah (2:144)
- Wine: 4 stages ending at 5:90-91
- Night prayer: 73:2-4 → 73:20
- Bequest: 2:180 → 4:11-12
- Widow waiting: 2:240 → 2:234
- Fighting: patience → permission → command

## Update Ayah Files
Set `naskh.status`: nasikh | mansukh | muhkam | disputed
Link with `naskh.abrogates` or `naskh.abrogated_by`
