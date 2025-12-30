#!/bin/bash
# Master script to run all automation in correct order
# Saves tokens by automating the workflow

set -e

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
BASE_DIR="$(dirname "$SCRIPT_DIR")"

echo "=============================================="
echo "Divine Version Control - Full Build Pipeline"
echo "=============================================="

cd "$BASE_DIR"

# Step 1: Fetch base data (if not already done)
if [ ! -d "quran/surahs" ] || [ $(ls quran/surahs/*.json 2>/dev/null | wc -l) -lt 114 ]; then
    echo ""
    echo "[1/6] Fetching Quran data from API..."
    python3 scripts/fetch_quran_data.py
else
    echo ""
    echo "[1/6] Quran data already exists, skipping fetch"
fi

# Step 2: Fetch hadith (if not already done)
if [ ! -d "sources/hadith" ] || [ $(ls sources/hadith/*.json 2>/dev/null | wc -l) -lt 5 ]; then
    echo ""
    echo "[2/6] Fetching hadith from sunnah.com..."
    python3 scripts/fetch_hadith.py
else
    echo ""
    echo "[2/6] Hadith already fetched, skipping"
fi

# Step 3: Link ayat to commits
echo ""
echo "[3/6] Linking ayat to commits..."
python3 scripts/link_ayat_to_commits.py

# Step 4: Update branch commit lists
echo ""
echo "[4/6] Updating branch commit lists..."
python3 scripts/update_branch_commits.py

# Step 5: Validate
echo ""
echo "[5/6] Validating project..."
python3 scripts/validate_project.py || true  # Don't fail on warnings

# Step 6: Generate git repo
echo ""
echo "[6/6] Generating git repository..."
python3 scripts/generate_git_repo.py

echo ""
echo "=============================================="
echo "Build complete!"
echo ""
echo "View the repository:"
echo "  cd output/repo && git log --oneline --graph --all | head -50"
echo "=============================================="
