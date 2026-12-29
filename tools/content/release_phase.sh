#!/usr/bin/env bash
# Rebuild and verify one phase end to end before you push.
#
#   tools/content/release_phase.sh 16                 # chapters + notebooks + deck + checks
#   SKIP_NOTEBOOKS=1 tools/content/release_phase.sh 16
#
# Steps: regenerate chapters (Phases 13-18 only), re-execute notebooks, rebuild the phase deck,
# build the site, lint every chapter, then run the browser checks for that phase plus a site sweep.
# Stops at the first failure. Review `git diff` before committing.
set -euo pipefail
N="${1:?usage: release_phase.sh <phase number>}"
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$ROOT"

say() { printf '\n== %s\n' "$*"; }

# 1. Chapters. Phases 13-18 are written straight from their scripts.
#    Phases 5-12 used a draft + assemble step and Phases 0-4 were written by hand: edit their MDX directly.
case "$N" in
  13|14|15|16|17) say "Chapters: phase $N"; (cd tools/content/chapters && python3 "ch$N.py") ;;
  18)             say "Chapters: phase 18"; (cd tools/content/chapters && python3 ch18.py && python3 ch18b.py) ;;
  *)              say "Chapters: phase $N is edited directly in docs/ (no standalone generator)" ;;
esac

# 2. Notebooks: rebuilt and executed top to bottom, so outputs are real.
if [[ -z "${SKIP_NOTEBOOKS:-}" ]]; then
  for f in tools/content/notebooks/phase"$N".py tools/content/notebooks/phase"$N"b.py; do
    [[ -f "$f" ]] || continue
    say "Notebooks: $f"; (cd tools/content/notebooks && python3 "$(basename "$f")")
  done
fi

# 3. Deck for the phase, if it has one.
DECK_DIR="tools/decks/phase-$N"
if [[ -d "$DECK_DIR" ]]; then
  OUT="$(sed -n 's#.*python3 deck.py \(\.\./\.\./\.\./static/decks/[^ `]*\.html\).*#\1#p' "$DECK_DIR/README.md" | head -1)"
  if [[ -n "$OUT" ]]; then
    say "Deck: $DECK_DIR -> ${OUT#../../../}"
    (cd "$DECK_DIR" && python3 deck.py "$OUT")
  fi
fi

# 4. Build (fails on any broken link), lint, then browser checks.
say "Build"; npm run build
say "Lint"; python3 tools/checks/lint_chapters.py
say "Browser checks"; python3 tools/checks/site_checks.py --phase "$N" --only chapters,a11y,external
say "Site sweep"; python3 tools/checks/site_checks.py --only sweep

say "Phase $N is ready: review git diff, then commit and push"
