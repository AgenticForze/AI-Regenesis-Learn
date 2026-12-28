# Phase 7 teaching deck generator

Builds `static/decks/phase-7-finetuning-alignment.html` (41 slides, 9 modules).

```bash
cd tools/decks/phase-7 && python3 deck.py ../../../static/decks/phase-7-finetuning-alignment.html
```

Slides live in `p7.py` (M00-M08), with shared builders in `helpers.py`. Shared templates are in `lib2.py` and `p_common.py`. `check.py` reports text overlaps using Playwright.
