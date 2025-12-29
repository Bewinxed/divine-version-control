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
