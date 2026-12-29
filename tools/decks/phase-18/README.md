# Phase 18 teaching deck generator

Builds `static/decks/phase-18-production-evals-fde.html` (54 slides, 10 modules).

```bash
cd tools/decks/phase-18 && python3 deck.py ../../../static/decks/phase-18-production-evals-fde.html
```

Slides live in `p18.py` (M00-M02), with shared builders in `helpers.py`. Shared templates are in `lib2.py` and `p_common.py`. `check.py` reports text overlaps using Playwright.
