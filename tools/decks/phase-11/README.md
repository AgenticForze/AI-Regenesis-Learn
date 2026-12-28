# Phase 11 teaching deck generator

Builds `static/decks/phase-11-multi-agent-systems.html` (46 slides, 10 modules).

```bash
cd tools/decks/phase-11 && python3 deck.py ../../../static/decks/phase-11-multi-agent-systems.html
```

Slides live in `p11.py` (M00-M09), with shared builders in `helpers.py`. Shared templates are in `lib2.py` and `p_common.py`. `check.py` reports text overlaps using Playwright.
