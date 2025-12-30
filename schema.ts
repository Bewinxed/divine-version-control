/**
 * Silsilat al-Wahy - Divine Version Control Schema
 * 
 * Models revelation history using git semantics:
 * - Branches (divine law periods + tahreef forks)
 * - Commits (individual changes to law)
 * - Tags (prophetic milestones)
 * - Merges (new prophet superseding previous)
 */

// =============================================================================
// COMMIT TYPES - Individual changes to divine law
// =============================================================================

/**
 * A Commit represents a single change to religious law or teaching.
 * Can be authorized (divine) or unauthorized (tahreef).
 */
interface Commit {
  id: string;                          // Unique ID: "circumcision", "trinity-doctrine"
  
  // Git metadata
  hash?: string;                       // Generated SHA for actual git repo
  parent_ids: string[];                // Parent commit(s) - empty for initial commits
  branch_id: string;                   // Which branch this commit is on
  
  // Commit info
  title: string;                       // Short description (git commit title)
  description: string;                 // Full description (git commit body)
  
  // Classification
  authorized: boolean;                 // Divine (true) or tahreef (false)
  change_type: ChangeType;
  category: ChangeCategory;
  
  // For authorized commits
  prophet?: string;                    // Which prophet brought this
  revelation_source?: string;          // "quran" | "torah_original" | "injeel_original"
  
  // For unauthorized commits (tahreef)
  tahreef_type?: TahreefType;
  human_source?: string;               // "paul", "nicaea_council", "rabbinical"
  approximate_date?: string;           // When this corruption occurred
  
  // What this commit does
  affects: {
    topic: string;                     // "dietary_law", "monotheism", "sabbath"
    previous_state?: string;           // What it was before
    new_state: string;                 // What it became
  };
  
  // If this abrogates something
  abrogates?: {
    commit_id: string;                 // Which commit this abrogates
    reason?: string;                   // Why (if stated in sources)
  };
  
  // If this confirms something
  confirms?: {
    commit_id: string;                 // Which commit this confirms
    notes?: string;
  };
  
  // If this corrects a tahreef
  corrects?: {
    tahreef_commit_id: string;         // Which tahreef this corrects
    restoration: string;               // What truth is restored
  };
  
  // Evidence
  source_ids: string[];                // References to Source records
  
  // Metadata
  created_at: string;
  updated_at: string;
  status: ContentStatus;
  research_notes?: string;
}

type ChangeType = 
  | "addition"           // New law/teaching added
  | "amendment"          // Existing law modified
  | "abrogation"         // Previous law cancelled (naskh)
  | "confirmation"       // Previous law reaffirmed (tasdeeq)
  | "correction"         // Restoring original after tahreef
  | "tahreef";           // ⚠️ Unauthorized human change

type ChangeCategory =
  | "aqeedah"            // Creed, theology
  | "fiqh"               // Law, rulings
  | "worship"            // Rituals, prayer
  | "narrative"          // Stories, history
  | "ethics"             // Moral teachings
  | "eschatology";       // End times

type TahreefType = 
  | "tahreef_lafzi"      // Textual corruption
  | "tahreef_manawi"     // Meaning corruption
  | "addition"           // Human addition
  | "deletion"           // Removed content
  | "concealment";       // Hidden truth (kitman)

// =============================================================================
// BRANCH TYPES - Periods of divine law + tahreef forks
// =============================================================================

/**
 * A Branch represents either:
 * - A period of divine law (authorized)
 * - A corruption fork (unauthorized/tahreef)
 */
interface Branch {
  id: string;                          // "mosaic-law", "christianity-tahreef"
  name: string;                        // Human-readable name
  name_arabic?: string;
  
  // Branch classification
  authorized: boolean;                 // Divine branch or tahreef fork
  branch_type: BranchType;
  
  // Git structure
  forked_from: string;                 // Parent branch ID
  fork_point_commit?: string;          // Commit ID where fork occurred
  merged_to?: string;                  // Branch ID this merged into (if merged)
  merge_commit?: string;               // The merge commit ID
  
  // For authorized branches
  prophet?: string;                    // Associated prophet
  era_start?: string;                  // Approximate start
  era_end?: string;                    // When superseded (merged)
  
  // For tahreef branches
  fork_reason?: string;                // Why/how did this fork happen
  fork_date?: string;                  // When corruption began
  still_active: boolean;               // Are people still following this?
  
  // Branch state
  protected: boolean;                  // No more commits allowed (main after Muhammad ﷺ)
  stale: boolean;                      // No longer receiving divine updates
  
  // Commits on this branch (ordered)
  commit_ids: string[];
  
  // Description
  description: string;
  
  // Metadata
  created_at: string;
  updated_at: string;
  status: ContentStatus;
}

type BranchType =
  | "main"               // The main divine truth branch
  | "prophetic"          // Law during a prophet's era
  | "tahreef";           // Unauthorized corruption fork

// =============================================================================
// TAG TYPES - Prophetic milestones
// =============================================================================

/**
 * A Tag marks a significant prophetic milestone.
 */
interface Tag {
  id: string;                          // "musa-v1", "isa-v1"
  name: string;                        // Human-readable
  name_arabic?: string;
  
  prophet: string;                     // Prophet name
  prophet_arabic: string;              // Arabic name
  
  // Git reference
  commit_id: string;                   // Points to a specific commit
  branch_id: string;                   // On which branch
  
  // What this milestone represents
  description: string;
  significance: string;                // Why this is a tag point
  
  // Metadata
  approximate_date?: string;
  source_ids: string[];
}

// =============================================================================
// MERGE TYPES - When new prophet supersedes previous
// =============================================================================

/**
 * A Merge represents when a new prophet's law supersedes previous.
 */
interface Merge {
  id: string;                          // "musa-supersedes-ibrahim"
  
  // What's being merged
  source_branch: string;               // Branch being merged from
  target_branch: string;               // Branch being merged to (usually main)
  
  // The merge commit
  merge_commit_id: string;
  
  // The new prophet/era taking over
  new_prophet: string;
  new_branch?: string;                 // New branch that starts from here
  
  // What happens to old branch
  old_branch_fate: "archived" | "continues_as_tahreef";
  
  // Description
  description: string;                 // What this merge represents
  
  // Evidence
  source_ids: string[];
}

// =============================================================================
// SOURCE TYPES - Primary evidence
// =============================================================================

/**
 * A Source is a primary piece of evidence.
 * We store actual text, not just links.
 */
interface Source {
  id: string;                          // "quran:2:79", "bukhari:7563"
  type: SourceType;
  
  // Actual content (stored, not just linked)
  arabic_text?: string;
  english_text: string;
  transliteration?: string;
  
  // URLs (multiple for redundancy)
  urls: {
    primary: string;
    archive?: string;
    alternative?: string;
  };
  
  // Attribution
  attribution: string;                 // Full citation
  collection?: string;
  reference_number?: string;
  
  // For hadith
  grading?: HadithGrading;
  narrator_chain?: string;
  
  // For tafsir
  mufassir?: string;
  covers_ayat?: string[];
  
  // Metadata
  retrieved_at: string;
  verified: boolean;
  notes?: string;
}

type SourceType = 
  | "quran"
  | "hadith"
  | "tafsir"
  | "scholarly"
  | "classical"
  | "historical";

type HadithGrading = "sahih" | "hasan" | "daif" | "mawdu" | "unknown";

// =============================================================================
// INDEX AND QUEUE TYPES
// =============================================================================

interface ProjectIndex {
  version: string;
  last_updated: string;
  
  stats: {
    total_commits: number;
    authorized_commits: number;
    tahreef_commits: number;
    total_branches: number;
    total_sources: number;
  };
  
  // Quick lookups
  commits: { [id: string]: string };       // id -> file path
  branches: { [id: string]: string };
  tags: { [id: string]: string };
  sources: { [id: string]: string };
}

interface TaskQueue {
  last_updated: string;
  pending: Task[];
  in_progress: Task[];
  completed: Task[];
  failed: Task[];
}

interface Task {
  id: string;
  type: TaskType;
  priority: "high" | "medium" | "low";
  description: string;
  details: Record<string, any>;
  created_at: string;
  started_at?: string;
  completed_at?: string;
  assigned_agent?: string;
  result?: string;
  error?: string;
}

type TaskType = 
  | "research_commit"      // Document a single commit
  | "map_branch"           // Map a branch structure
  | "fetch_source"         // Fetch and archive a source
  | "validate"             // Validate content
  | "generate_git";        // Generate actual git repo

type ContentStatus = "stub" | "draft" | "complete" | "verified";

// =============================================================================
// GIT GENERATION TYPES
// =============================================================================

/**
 * Configuration for generating actual git repository.
 */
interface GitRepoConfig {
  output_path: string;                 // Where to create the repo
  
  // Commit message format
  commit_template: string;             // Template for commit messages
  
  // What to include in commits
  include_sources: boolean;            // Include source files in commits
  include_metadata: boolean;           // Include JSON metadata
  
  // Branch naming
  branch_prefix?: string;              // Optional prefix for branch names
}

/**
 * Output structure of generated git repo.
 */
interface GeneratedRepo {
  path: string;
  branches: string[];
  tags: string[];
  total_commits: number;

  // Statistics
  stats: {
    authorized_commits: number;
    tahreef_commits: number;
    merges: number;
  };
}

// =============================================================================
// QURAN TYPES - Complete Quranic mapping with verse-level detail
// =============================================================================

/**
 * A Surah (Chapter) of the Quran.
 */
interface Surah {
  number: number;                    // 1-114
  name_arabic: string;               // الفاتحة
  name_transliteration: string;      // Al-Fatiha
  name_english: string;              // The Opening

  ayah_count: number;                // Number of verses
  revelation_period: RevelationPeriod;
  revelation_order: number;          // Order of revelation (1-114)

  // Location in Quran
  juz_start: number;
  juz_end: number;

  // Content
  themes: string[];
  summary: string;

  // All ayat in this surah
  ayah_ids: string[];                // ["1:1", "1:2", ...]

  // Naskh statistics for this surah
  naskh_stats: {
    nasikh_count: number;            // Verses that abrogate others
    mansukh_count: number;           // Verses that are abrogated
    disputed_count: number;          // Disputed naskh cases
  };

  // Git integration
  first_commit_id?: string;          // First commit when this surah was revealed

  created_at: string;
  updated_at: string;
  status: ContentStatus;
}

type RevelationPeriod = "makki" | "madani" | "mixed";

/**
 * An Ayah (Verse) of the Quran.
 * Contains 3 detail levels as requested.
 */
interface Ayah {
  id: string;                        // "2:255" (surah:ayah)
  surah_number: number;
  ayah_number: number;

  // Location
  juz: number;                       // 1-30
  hizb: number;                      // 1-60
  rub: number;                       // Quarter of hizb (1-240)
  page_madani: number;               // Page in Madani mushaf

  // Text - multiple forms
  text: {
    arabic_uthmani: string;          // Uthmani script
    arabic_simple: string;           // Simplified Arabic
    transliteration: string;
  };

  // Translations
  translations: {
    en_sahih: string;                // Sahih International
    en_pickthall?: string;           // Pickthall
    en_yusuf_ali?: string;           // Yusuf Ali
  };

  // Revelation Context
  revelation: {
    period: RevelationPeriod;        // Inherited from surah usually
    order_in_revelation?: number;    // Surah revelation order
    asbab_al_nuzul?: string;         // Occasion of revelation (if known)
    asbab_source_ids?: string[];     // Hadith sources for occasion
    historical_context?: string;     // Historical background
  };

  // ==========================================================================
  // THREE DETAIL LEVELS (as requested by user)
  // ==========================================================================

  levels: {
    scholarly: ScholarlyDetail;      // Full scholarly analysis
    core: CoreDetail;                // Core information
    commandment: CommandmentDetail;  // Legal ruling focus
  };

  // ==========================================================================
  // NASKH (ABROGATION) - Both models as requested
  // ==========================================================================

  naskh: {
    status: NaskhStatus;

    // Model 1: Verse-to-verse links
    abrogates?: string[];            // Ayah IDs this verse abrogates (nasikh)
    abrogated_by?: string[];         // Ayah IDs that abrogate this (mansukh)

    // Model 2: Ruling-based tracking
    ruling_track_id?: string;        // Links to RulingTrack for evolution
    ruling_stage?: number;           // Stage in ruling evolution (1,2,3...)

    // Scholarly notes on naskh
    naskh_notes?: string;
    disputed_opinions?: string[];
  };

  // Cross-references
  related_ayat?: string[];           // Other related verses

  // Git integration
  commit_id?: string;                // If this ayah is tied to a commit

  created_at: string;
  updated_at: string;
  status: ContentStatus;
}

type NaskhStatus =
  | "nasikh"       // This verse abrogates another
  | "mansukh"      // This verse is abrogated
  | "muhkam"       // This verse is definitive, not abrogated
  | "disputed"     // Scholars differ on naskh status
  | "partial";     // Partially abrogated

/**
 * Full scholarly detail for an ayah.
 */
interface ScholarlyDetail {
  // Tafsir excerpts from major mufassirun
  tafsir_excerpts: {
    ibn_kathir?: string;
    tabari?: string;
    qurtubi?: string;
    saadi?: string;
    baghawi?: string;
  };

  // Linguistic analysis
  linguistic_notes?: string;
  key_terms?: {
    arabic: string;
    transliteration: string;
    meaning: string;
  }[];

  // Thematic classification
  themes: string[];

  // Cross-references within Quran
  related_ayat: string[];

  // Related hadith
  related_hadith_ids?: string[];

  // Scholarly notes
  scholarly_notes: string;

  // Sources used
  source_ids: string[];
}

/**
 * Core information for an ayah (medium detail level).
 */
interface CoreDetail {
  summary: string;                   // 1-2 sentence summary
  category: AyahCategory;            // Primary category
  themes: string[];                  // Key themes
  key_message?: string;              // The main takeaway
}

type AyahCategory =
  | "aqeedah"        // Creed, theology, tawheed
  | "fiqh"           // Legal rulings
  | "worship"        // Acts of worship
  | "ethics"         // Moral teachings
  | "narrative"      // Stories of prophets, nations
  | "eschatology"    // Day of Judgment, afterlife
  | "nature"         // Signs in creation
  | "dialogue"       // Conversations, responses
  | "supplication"   // Duas
  | "general";       // General guidance

/**
 * Commandment-focused detail for an ayah.
 */
interface CommandmentDetail {
  has_hukm: boolean;                 // Does this contain a legal ruling?
  commandments: Commandment[];       // List of commandments if any
  addressed_to: AddressedTo;         // Who is being addressed
}

type AddressedTo =
  | "all_mankind"     // يا أيها الناس
  | "believers"       // يا أيها الذين آمنوا
  | "prophet"         // يا أيها النبي / يا أيها الرسول
  | "people_of_book"  // يا أهل الكتاب
  | "bani_israel"     // يا بني إسرائيل
  | "hypocrites"      // Addressing munafiqun
  | "disbelievers"    // Addressing kafirin
  | "general";        // No specific address

/**
 * A Commandment (hukm) extracted from an ayah.
 */
interface Commandment {
  id: string;                        // Unique ID
  ayah_id: string;                   // Source ayah

  // Classification
  type: CommandmentType;
  ruling_area: RulingArea;

  // Description
  command_arabic?: string;           // The actual command phrase
  description: string;               // What is commanded/prohibited

  // Status
  still_applicable: boolean;         // false if abrogated
  abrogated_by?: string;             // Ayah ID if abrogated
  abrogation_notes?: string;

  // Evidence
  source_ids?: string[];             // Additional sources (hadith, etc.)
}

type CommandmentType =
  | "fard"           // Obligatory (definite)
  | "wajib"          // Obligatory (less definite)
  | "haram"          // Prohibited
  | "makruh"         // Disliked
  | "mandub"         // Recommended
  | "mubah";         // Permissible

type RulingArea =
  | "salah"          // Prayer
  | "sawm"           // Fasting
  | "zakat"          // Charity
  | "hajj"           // Pilgrimage
  | "taharah"        // Purification
  | "food_drink"     // Dietary laws
  | "marriage"       // Marriage, divorce
  | "inheritance"    // Mirath
  | "transactions"   // Business, contracts
  | "jihad"          // Struggle, warfare
  | "criminal"       // Hudud, punishments
  | "testimony"      // Witnesses, oaths
  | "ethics"         // Moral commands
  | "aqeedah"        // Belief requirements
  | "social"         // Social interactions
  | "other";

// =============================================================================
// RULING TRACK - For tracking evolution of rulings (gradual revelation)
// =============================================================================

/**
 * Tracks the evolution of a ruling through multiple stages.
 * Example: Wine prohibition went through 4 stages.
 */
interface RulingTrack {
  id: string;                        // "wine-prohibition", "qibla-direction"
  topic: string;                     // Human-readable topic
  topic_arabic?: string;

  description: string;               // What this ruling track covers

  // Stages in chronological revelation order
  stages: RulingStage[];

  // Final state
  final_ruling: string;              // The final ruling
  final_ayah_id: string;             // The ayah establishing final ruling

  // Classification
  ruling_area: RulingArea;

  // Notes
  scholarly_notes?: string;

  created_at: string;
  updated_at: string;
}

interface RulingStage {
  stage: number;                     // 1, 2, 3...
  ayah_id: string;                   // The ayah for this stage
  ruling_state: string;              // What the ruling was at this stage
  date_context?: string;             // Approximate time (Makki, early Madani, etc.)
  notes?: string;
}

// =============================================================================
// NASKH INDEX - Master index of all abrogation relationships
// =============================================================================

interface NaskhIndex {
  last_updated: string;

  // Summary stats
  stats: {
    total_nasikh: number;            // Total abrogating verses
    total_mansukh: number;           // Total abrogated verses
    total_disputed: number;          // Disputed cases
    total_ruling_tracks: number;     // Evolved rulings
  };

  // Direct verse-to-verse pairs
  verse_pairs: NaskhPair[];

  // Ruling evolution tracks
  ruling_track_ids: string[];
}

interface NaskhPair {
  nasikh_ayah: string;               // Abrogating verse
  mansukh_ayah: string;              // Abrogated verse
  naskh_type: "hukm" | "tilawa" | "both"; // What is abrogated
  certainty: "definite" | "probable" | "disputed";
  scholarly_view?: string;           // Majority opinion
  dissenting_views?: string[];       // Minority opinions
  source_ids?: string[];
}

// =============================================================================
// COMMANDMENT INDEX - Master index of all legal rulings
// =============================================================================

interface CommandmentIndex {
  last_updated: string;

  stats: {
    total_commandments: number;
    by_type: { [key in CommandmentType]: number };
    by_area: { [key in RulingArea]: number };
    abrogated_count: number;
  };

  // All commandment IDs grouped by area
  by_area: { [key in RulingArea]: string[] };

  // All commandment IDs grouped by surah
  by_surah: { [surah: number]: string[] };
}

// =============================================================================
// EXPANDED TASK TYPES for Quran processing
// =============================================================================

type TaskType =
  | "research_commit"      // Document a single commit
  | "map_branch"           // Map a branch structure
  | "fetch_source"         // Fetch and archive a source
  | "validate"             // Validate content
  | "generate_git"         // Generate actual git repo
  // New Quran-specific tasks
  | "process_surah"        // Process an entire surah
  | "process_ayah"         // Process a single ayah
  | "research_naskh"       // Research naskh relationships
  | "extract_commandments" // Extract commandments from ayat
  | "create_ruling_track"; // Create a ruling evolution track
