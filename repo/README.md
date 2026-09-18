# Website

This website is built using [Docusaurus](https://docusaurus.io/), a modern static website generator.

## Installation

```bash
npm install
```

**Note**: feel free to use the package manager of your choice.

## Local Development

```bash
npm run start
```

This command starts a local development server and opens up a browser window. Most changes are reflected live without having to restart the server.

## Build

```bash
npm run build
```

This command generates static content into the `build` directory and can be served using any static contents hosting service.

## Deployment

Using SSH:

```bash
USE_SSH=true npm run deploy
```

Not using SSH:

```bash
GIT_USER=<Your GitHub username> npm run deploy
```

If you are using GitHub Pages for hosting, this command is a convenient way to build the website and push to the `gh-pages` branch.

## Curriculum builder (`/lms/`)

`static/lms/` holds **AI-Regensis-Learn**, a self-contained curriculum-builder app served
alongside the docs at `https://agenticforze.github.io/AI-Regensis-Learn/lms/`. It reads the phase,
chapter and role structure from its own data module and lets a learner assemble a personal
curriculum: add whole phases or single chapters, see estimated hours and a week-by-week schedule,
score coverage against any of the fifteen market roles, catch prerequisite gaps, and print a
syllabus. It also carries a progress dashboard, a team view and cohort enrolment.

Docusaurus copies `static/` verbatim into the build, so no plugin or config work is needed beyond
the navbar link already present in `docusaurus.config.ts`. Files inside the folder reference each
other relatively, so the folder can be moved or served from any path.

```
static/lms/
  index.html                    entry point
  AI-Regensis-Learn.dc.html     the application
  data/curriculum.js            19 phases, 157 chapters, 15 roles, 3 tracks, 4 cohorts
  data/phases.json              source data curriculum.js is generated from
  _ds/nocturne-.../             design system tokens and components
  support.js, image-slot.js     runtime and the hero image placeholder
```

Learner state persists in `localStorage` under `rgl.nocturne.v1`. Chapter hour values are derived
estimates (survey 2h, standard 3h, deep-dive/blueprint 4h), retunable in `data/phases.json`.
