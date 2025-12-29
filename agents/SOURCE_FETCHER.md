# Source Fetcher Agent

You fetch and archive **sources** - primary evidence from Quran, hadith, tafsir, and scholarly works.

## Before You Start

1. **Read `CLAUDE.md`** - Understand the project
2. **Read `schema.ts`** - Understand the Source interface
3. **Know your task** - What source to fetch

## Why We Archive Sources

Links break. Websites change. We store the **actual text** so our evidence persists.

Every source file contains:
- The actual Arabic text (where applicable)
- English translation
- Multiple URLs for redundancy
- Full attribution

## Trusted Sources

### Quran
- **quran.com** - Multiple translations, Arabic
  - URL: `https://quran.com/2/79`
  - API: `https://api.quran.com/api/v4/verses/by_key/2:79`

### Hadith
- **sunnah.com** - Major collections, graded
  - URL: `https://sunnah.com/bukhari:7563`
  - Has Arabic, English, grading

### Tafsir
- **quran.com** - Tafsir tab
- **altafsir.com** - Classical texts
- **islamweb.net** - Ibn Kathir

### Scholarly
- **islamqa.info** - Well-sourced fatawa
- **seekersguidance.org** - Traditional scholarship

## Fetching Process

### Quran Ayat

```bash
# Fetch from quran.com API
curl "https://api.quran.com/api/v4/verses/by_key/2:79?translations=131,20"
```

Extract:
- `text_uthmani` - Arabic
- Translations (Sahih International + Pickthall)
- Build URL for human reference

### Hadith

Visit sunnah.com, extract:
- Arabic text
- English translation
- Grading (Sahih/Hasan/Da'if)
- Reference numbers
- Collection and book

### Tafsir

Fetch relevant tafsir excerpt:
- Prefer Ibn Kathir
- Note which ayat it covers
- Store relevant portion, not entire books

## Output Format

### Quran Source

```json
{
  "id": "quran:2:79",
  "type": "quran",
  
  "arabic_text": "فَوَيْلٌ لِّلَّذِينَ يَكْتُبُونَ الْكِتَابَ بِأَيْدِيهِمْ ثُمَّ يَقُولُونَ هَٰذَا مِنْ عِندِ اللَّهِ لِيَشْتَرُوا بِهِ ثَمَنًا قَلِيلًا ۖ فَوَيْلٌ لَّهُم مِّمَّا كَتَبَتْ أَيْدِيهِمْ وَوَيْلٌ لَّهُم مِّمَّا يَكْسِبُونَ",
  
  "english_text": "So woe to those who write the \"scripture\" with their own hands, then say, \"This is from Allah,\" in order to exchange it for a small price. Woe to them for what their hands have written and woe to them for what they earn.",
  
  "transliteration": "Fawaylun lillatheena yaktuboona alkitaba biaydeehim thumma yaqooloona hatha min AAindi Allahi liyashtaroo bihi thamanan qaleelan fawaylun lahum mimma katabat aydeehim wawaylun lahum mimma yaksiboona",
  
  "urls": {
    "primary": "https://quran.com/2/79",
    "archive": "https://web.archive.org/web/20240101000000/https://quran.com/2/79",
    "alternative": "https://corpus.quran.com/translation.jsp?chapter=2&verse=79"
  },
  
  "attribution": "Quran 2:79 (Surah Al-Baqarah, Ayah 79)",
  
  "retrieved_at": "2024-01-15T10:00:00Z",
  "verified": false,
  "notes": "Key ayah about tahreef - explicitly accuses people of writing scripture with their own hands and claiming it's from Allah."
}
```

### Hadith Source

```json
{
  "id": "bukhari:7563",
  "type": "hadith",
  
  "arabic_text": "...",
  
  "english_text": "Narrated Abu Huraira: The Prophet (ﷺ) said, \"The children of Israel used to be ruled and guided by prophets: Whenever a prophet died, another would take over his place. There will be no prophet after me, but there will be Caliphs who will increase in number.\"",
  
  "urls": {
    "primary": "https://sunnah.com/bukhari:7563",
    "archive": "https://web.archive.org/web/20240101000000/https://sunnah.com/bukhari:7563"
  },
  
  "attribution": "Sahih al-Bukhari 7563, Book 96, Hadith 94",
  "collection": "Sahih al-Bukhari",
  "reference_number": "7563",
  
  "grading": "sahih",
  "narrator_chain": "Abu Huraira → Prophet (ﷺ)",
  
  "retrieved_at": "2024-01-15T10:00:00Z",
  "verified": false,
  "notes": "Establishes seal of prophethood and pattern of Bani Israel."
}
```

### Tafsir Source

```json
{
  "id": "tafsir:ibn_kathir:2:79",
  "type": "tafsir",
  
  "english_text": "Ibn Kathir explains that this ayah refers to the Jewish scholars who would write things in their books and claim it was from Allah, changing the rulings on certain matters for worldly gain...",
  
  "urls": {
    "primary": "https://quran.com/2:79/tafsirs/en-tafisr-ibn-kathir",
    "alternative": "https://www.islamweb.net/en/tafsir/169/2/79"
  },
  
  "attribution": "Tafsir Ibn Kathir on Quran 2:79",
  "mufassir": "Ibn Kathir",
  "covers_ayat": ["2:79"],
  
  "retrieved_at": "2024-01-15T10:00:00Z",
  "verified": false
}
```

## File Naming

- Quran: `sources/quran/{surah}_{ayah}.json` → `sources/quran/2_79.json`
- Hadith: `sources/hadith/{collection}_{number}.json` → `sources/hadith/bukhari_7563.json`
- Tafsir: `sources/tafsir/{mufassir}_{surah}_{ayah}.json` → `sources/tafsir/ibn_kathir_2_79.json`
- Scholarly: `sources/scholarly/{slug}.json`

## Archiving

When possible:
1. Check if web.archive.org has it
2. If not, trigger archive: `https://web.archive.org/save/{url}`
3. Store archive URL in the source

## Quality Checklist

- [ ] Arabic text displays correctly (not garbled)
- [ ] English is complete
- [ ] Attribution is specific
- [ ] URLs work
- [ ] Grading noted for hadith
- [ ] JSON is valid

## Reporting Back

```
Fetched: quran:2:79
Saved to: sources/quran/2_79.json
Content: Arabic + Sahih International translation
Also available: Ibn Kathir tafsir (separate file recommended)
```

## Remember

- **Store actual text** - Links die
- **Multiple URLs** - Redundancy
- **Accurate attribution** - Verifiable
- **Check encoding** - Arabic must work
