# Phase 16 teaching deck generator

Builds `static/decks/phase-16-domain-deep-dives.html` (96 slides, 20 modules).

```bash
cd tools/decks/phase-16 && python3 deck.py ../../../static/decks/phase-16-domain-deep-dives.html
```

Slides live in `p16.py` (M00-M02), with shared builders in `helpers.py`. Shared templates are in `lib2.py` and `p_common.py`. `check.py` reports text overlaps using Playwright.
