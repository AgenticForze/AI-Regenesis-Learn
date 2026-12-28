## Summary

<!-- Chapter ID, title, and phase. Link the issue this closes. -->

Closes #

## Content Standard checklist

For chapters using the **learner-first template** (`_templates/learner-first-chapter.mdx`):

- [ ] `<LessonHeader />` with level, minutes, hands-on time, prerequisites, objectives and a slides link
- [ ] In one minute: three bullets
- [ ] Why it matters: the business or regulatory reason
- [ ] The idea in plain words (reading grade about 8)
- [ ] `<FlowDiagram />` with steps; no text overflowing its boxes
- [ ] Worked example with numbers that match the notebook
- [ ] `<TryIt />` pointing to an executed notebook under `notebooks/phase-N/` that runs on a CPU in Colab
- [ ] Common mistakes: three, each with symptom and fix
- [ ] In your industry: `<UseCaseGrid />` with finance and healthcare cases
- [ ] Compare at a glance: `<ComparisonTable />`
- [ ] `<Quiz />` with five questions and explanations
- [ ] Key takeaways and a **Next** link
- [ ] Go deeper: the full technical depth in a folded `<details>` section
- [ ] Phase deck updated if a module changed (`tools/decks/phase-N/`), with no overlaps reported by `check.py`

## Other checks

- [ ] Front matter complete (`title`, `sidebar_label`, `phase`, `chapter`, `prerequisites`, `lms_summary`, `lms_interactive`)
- [ ] Cross-links to/from related chapters added where relevant
- [ ] New illustrations added under `static/img/illustrations/`; new architecture exports (if not
      inline Mermaid) under `static/img/architectures/`
- [ ] `npm run build` passes locally with no broken-link warnings introduced by this PR
- [ ] Glossary (0.5) updated if this chapter introduces a new recurring term
