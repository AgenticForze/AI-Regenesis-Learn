# Phase 5 teaching deck generator

Builds `static/decks/phase-5-prompt-engineering.html` (46 slides, 10 modules).

```bash
cd tools/decks/phase-5 && python3 deck.py ../../../static/decks/phase-5-prompt-engineering.html
```

Slides live in `p5.py` (M00-M09). Shared templates are in `lib2.py` and `p_common.py`. `check.py` reports text overlaps using Playwright.
