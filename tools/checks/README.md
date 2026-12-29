# Release checks

The checks every release had to pass before deploy. Run them after `npm run build`.

| Script | What it checks |
| --- | --- |
| `lint_chapters.py` | Each learner-first chapter: front matter, required sections and components, quiz size, notebook file exists, unescaped dollar amounts, placeholders |
| `site_checks.py` | In a real browser, against the built site served under the production base path: every chapter at 1280 and 390 px (no sideways scroll, Colab and slide links correct, no diagram label overflowing its box), a sweep of every page (HTTP 200, no overflow, no JavaScript errors), WCAG 2 A/AA with axe-core on key pages and one chapter per phase, and no requests to other hosts |

```bash
npm run build
python3 tools/checks/lint_chapters.py
python3 tools/checks/site_checks.py                     # all checks
python3 tools/checks/site_checks.py --phase 16 --only chapters
```

Both exit with code 1 on any failure, so they can run in CI. `site_checks.py` uses Playwright's Chromium; set
`CHROME=/path/to/chrome` to use an installed browser instead.

The site build itself is a check too: `onBrokenLinks: 'throw'` fails the build on any broken internal link.
