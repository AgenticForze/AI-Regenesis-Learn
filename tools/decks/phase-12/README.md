# Phase 12 teaching deck generator

Builds `static/decks/phase-12-frameworks-protocols-deep-dive.html` (11 slides, 3 modules).

```bash
cd tools/decks/phase-12 && python3 deck.py ../../../static/decks/phase-12-frameworks-protocols-deep-dive.html
```

Slides live in `p12.py` (M00-M02), with shared builders in `helpers.py`. Shared templates are in `lib2.py` and `p_common.py`. `check.py` reports text overlaps using Playwright.
