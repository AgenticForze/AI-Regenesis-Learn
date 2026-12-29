# Contributing to Regenesis Learn

This site grows continuously — there's no "big launch" being held back. Every merge to `main`
deploys automatically and the new/updated chapter appears on the Recently Added page. Here's how
a chapter gets from idea to published page.

## 1. Open an issue

Start every new chapter (or substantial expansion) from an issue using the
[`new-chapter-proposal`](.github/ISSUE_TEMPLATE/new-chapter-proposal.md) template: concept, phase
and chapter number, why it belongs, and which domains' use cases will be hardest to source.

## 2. Author on a branch

Start from the shared skeleton so the Content Standard is enforced structurally, not just by
convention:

- `_templates/learner-first-chapter.mdx`: the learner-first template every live chapter uses
  (In one minute, Why it matters, The idea in plain words, an interactive diagram, a worked
  example, a notebook, common mistakes, industry use cases, a comparison, a quiz, key takeaways
  and a folded Go deeper section).
- `_templates/concept-chapter.mdx` and `_templates/landscape-chapter.mdx` are the older
  seven-section and four-section templates, kept for reference only.

Copy the template into the correct `docs/<phase-folder>/` directory, fill in front matter
(`title`, `sidebar_label`, `phase`, `chapter`, `prerequisites`, `lms_summary`, `lms_interactive`),
and write the content. Add an executed notebook under `notebooks/phase-N/` and, if the phase
deck needs a new module, update its generator under `tools/decks/phase-N/`.

Use the shared components rather than hand-rolled Markdown for these parts:

| Part | Component |
|---|---|
| Header (level, time, prerequisites, objectives, slides link) | `<LessonHeader />` |
| Interactive step-through diagram | `<FlowDiagram />` |
| Notebook call-out with an Open in Colab button | `<TryIt />` |
| In your industry | `<UseCaseGrid />` |
| Compare at a glance | `<ComparisonTable />` |
| Check your understanding | `<Quiz />` |

Before opening a PR, run `npm run build`, then `python3 tools/checks/lint_chapters.py` and `python3 tools/checks/site_checks.py`, and fix every issue they report (see [tools/checks](tools/checks)). The same linter is taught in the [18.7 notebook](notebooks/phase-18/18-7-chapter-linter.ipynb).

## 3. Open a PR

The [PR template](.github/PULL_REQUEST_TEMPLATE.md) mirrors the Content Standard — fill in every
checkbox honestly; a chapter isn't done until it's checked, not just written.

## 4. Review & merge

A reviewer checks the boxes above plus general accuracy. Merging to `main` triggers the GitHub
Actions build/deploy (`.github/workflows/deploy.yml`) and the chapter appears on the Recently
Added page automatically — no manual publish step.

## Local development

```bash
npm install
npm start        # local dev server with hot reload
npm run build     # production build — run this before opening a PR to catch broken links
```

## Quarterly review passes

Periodic judge-LLM review passes (the process that produced this site's v3/v4/v5 curriculum
revisions) are recommended quarterly to catch new production patterns before they become content
gaps. If you're running one, open a single tracking issue listing every gap found and link the
chapter PR that closes each one.
