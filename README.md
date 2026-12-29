# Website

This website is built using [Docusaurus](https://docusaurus.io/), a modern static website generator.

Regenesis Learn is a free, open curriculum and in-browser learning app: production AI for regulated industries
(finance, healthcare and telecom). Live site: https://agenticforze.github.io/AI-Regenesis-Learn/

## What's in the app

- **Courses** (`/courses`): 19 phases as courses, with search and level and track filters.
- **My learning** (`/dashboard`): learning plan (track and hours per week), progress, quiz scores, continue where you left off, and backup, restore and reset of progress.
- **Chapters**: every chapter ends with *Mark chapter complete*; passing its quiz also completes it, and completed chapters get a tick in the sidebar.
- **Search**: local, offline search across all docs (`@easyops-cn/docusaurus-search-local`).
- **Privacy**: no accounts, analytics or third-party requests. Progress is stored in the browser's localStorage (`src/lib/progress.ts`).

The catalog used by these pages (`src/data/catalog.json`) is generated from the docs on every build by `scripts/sync-lms.mjs`.

## How the content is built and checked

- [`tools/content/`](tools/content): the chapter and notebook generators, and `release_phase.sh`, which rebuilds and verifies one phase end to end.
- [`tools/decks/`](tools/decks): one slide-deck generator per phase.
- [`tools/checks/`](tools/checks): the release checks (chapter linter; browser checks for links, layout, diagrams, accessibility and privacy).

```bash
npm run build && python3 tools/checks/lint_chapters.py && python3 tools/checks/site_checks.py
```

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
