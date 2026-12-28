# Phase 14 teaching deck generator

Builds `static/decks/phase-14-hyperscaler-platforms.html` (51 slides, 11 modules).

```bash
cd tools/decks/phase-14 && python3 deck.py ../../../static/decks/phase-14-hyperscaler-platforms.html
```

Slides live in `p14.py` (M00-M02), with shared builders in `helpers.py`. Shared templates are in `lib2.py` and `p_common.py`. `check.py` reports text overlaps using Playwright.
