# Phase 13 teaching deck generator

Builds `static/decks/phase-13-build-your-own-llm-slm.html` (76 slides, 16 modules).

```bash
cd tools/decks/phase-13 && python3 deck.py ../../../static/decks/phase-13-build-your-own-llm-slm.html
```

Slides live in `p13.py` (M00-M02), with shared builders in `helpers.py`. Shared templates are in `lib2.py` and `p_common.py`. `check.py` reports text overlaps using Playwright.
