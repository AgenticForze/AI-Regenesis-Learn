# Phase 1 teaching deck generator

Builds `static/decks/phase-1-ai-ml-foundations.html` (81 slides, 11 modules).

```bash
cd tools/decks/phase-1 && python3 deck.py ../../../static/decks/phase-1-ai-ml-foundations.html
```

Slides live in `p1_a.py` (M00-M03), `p1_b.py` (M04-M06) and `p1_c.py` (M07-M10). `check.py` reports text overlaps using Playwright.
