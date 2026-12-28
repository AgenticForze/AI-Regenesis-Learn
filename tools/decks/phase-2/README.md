# Phase 2 teaching deck generator

Builds `static/decks/phase-2-deep-learning-foundations.html` (60 slides, 10 modules).

```bash
cd tools/decks/phase-2 && python3 deck.py ../../../static/decks/phase-2-deep-learning-foundations.html
```

Slides live in `p2_a.py` (M00-M04) and `p2_b.py` (M05-M09). Shared templates are in `lib2.py` and `p_common.py`. `check.py` reports text overlaps using Playwright.
