# Phase 3 teaching deck generator

Builds `static/decks/phase-3-nlp-llm-foundations.html` (51 slides, 9 modules).

```bash
cd tools/decks/phase-3 && python3 deck.py ../../../static/decks/phase-3-nlp-llm-foundations.html
```

Slides live in `p3_a.py` (M00-M04) and `p3_b.py` (M05-M08). Shared templates are in `lib2.py` and `p_common.py`. `check.py` reports text overlaps using Playwright.
