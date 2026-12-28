# Phase 4 teaching deck generator

Builds `static/decks/phase-4-generative-ai-foundations.html` (44 slides, 9 modules).

```bash
cd tools/decks/phase-4 && python3 deck.py ../../../static/decks/phase-4-generative-ai-foundations.html
```

Slides live in `p4_a.py` (M00-M04) and `p4_b.py` (M05-M08). Shared templates are in `lib2.py` and `p_common.py`. `check.py` reports text overlaps using Playwright.
