# Phase 10 teaching deck generator

Builds `static/decks/phase-10-agentic-architectures.html` (56 slides, 12 modules).

```bash
cd tools/decks/phase-10 && python3 deck.py ../../../static/decks/phase-10-agentic-architectures.html
```

Slides live in `p10.py` (M00-M11), with shared builders in `helpers.py`. Shared templates are in `lib2.py` and `p_common.py`. `check.py` reports text overlaps using Playwright.
