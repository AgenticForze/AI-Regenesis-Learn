# Phase 15 teaching deck generator

Builds `static/decks/phase-15-enterprise-agentops-governance.html` (61 slides, 13 modules).

```bash
cd tools/decks/phase-15 && python3 deck.py ../../../static/decks/phase-15-enterprise-agentops-governance.html
```

Slides live in `p15.py` (M00-M02), with shared builders in `helpers.py`. Shared templates are in `lib2.py` and `p_common.py`. `check.py` reports text overlaps using Playwright.
