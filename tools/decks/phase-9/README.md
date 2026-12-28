# Phase 9 teaching deck generator

Builds `static/decks/phase-9-agentic-frameworks-landscape.html` (41 slides, 9 modules).

```bash
cd tools/decks/phase-9 && python3 deck.py ../../../static/decks/phase-9-agentic-frameworks-landscape.html
```

Slides live in `p9.py` (M00-M08), with shared builders in `helpers.py`. Shared templates are in `lib2.py` and `p_common.py`. `check.py` reports text overlaps using Playwright.
