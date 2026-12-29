import { promises as fs } from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const docsDir = path.join(root, 'docs');
const lmsDir = path.join(root, 'static', 'lms', 'data');
const curriculumPath = path.join(lmsDir, 'curriculum.js');
const phasesPath = path.join(lmsDir, 'phases.json');

async function walk(dir) {
  const entries = await fs.readdir(dir, { withFileTypes: true });
  const files = await Promise.all(entries.map((entry) => {
    const fullPath = path.join(dir, entry.name);
    return entry.isDirectory() ? walk(fullPath) : [fullPath];
  }));
  return files.flat();
}

function frontMatter(source) {
  const match = source.match(/^---\r?\n([\s\S]*?)\r?\n---(?:\r?\n|$)/);
  if (!match) return {};
  const fields = {};
  for (const line of match[1].split(/\r?\n/)) {
    const field = line.match(/^([\w-]+):\s*(.*?)\s*$/);
    if (field) fields[field[1]] = field[2].replace(/^['"]|['"]$/g, '');
  }
  return fields;
}

function firstParagraph(source) {
  const body = source.replace(/^---\r?\n[\s\S]*?\r?\n---\r?\n?/, '');
  const paragraph = body.split(/\r?\n\s*\r?\n/).find((block) =>
    block.trim() && !block.trim().startsWith('#') && !block.trim().startsWith('import ') && !block.trim().startsWith('<'));
  return paragraph ? paragraph.replace(/\r?\n/g, ' ').replace(/\[(.*?)\]\([^)]*\)/g, '$1').trim() : '';
}

function parseTags(value) {
  if (!value) return undefined;
  return value.replace(/^\[|\]$/g, '').split(',').map((tag) => tag.trim().replace(/^['"]|['"]$/g, '')).filter(Boolean);
}

async function publishedChapters() {
  const files = (await walk(docsDir)).filter((file) => /\.(md|mdx)$/.test(file));
  const chapters = [];
  for (const file of files) {
    const fileName = path.basename(file);
    if (fileName === 'index.md' || fileName === 'index.mdx') continue;
    const source = await fs.readFile(file, 'utf8');
    const meta = frontMatter(source);
    if (!meta.chapter || !meta.title) continue;
    const routeDirectories = path.relative(docsDir, path.dirname(file)).split(path.sep)
      .map((directory, index) => index === 0 ? directory.replace(/^\d{2}-/, '') : directory);
    const chapterSlug = path.basename(file, path.extname(file));
    chapters.push({
      id: String(meta.chapter), title: meta.title,
      url: `../docs/${routeDirectories.concat(chapterSlug).join('/')}`,
      summary: meta.lms_summary || firstParagraph(source),
      hours: meta.lms_hours ? Number(meta.lms_hours) : undefined,
      tags: parseTags(meta.lms_tags),
      presentationUrl: meta.lms_presentation ? `../slides/${meta.lms_presentation}` : undefined,
      interactiveUrl: meta.lms_interactive ? `../decks/${meta.lms_interactive}` : undefined,
    });
  }
  return chapters;
}

function phaseDataFromCurriculum(source) {
  const start = source.indexOf('export const PHASES = ');
  const end = source.indexOf('\n\nexport const ROLES =', start);
  if (start < 0 || end < 0) throw new Error('Could not find the PHASES export in curriculum.js.');
  const jsonStart = start + 'export const PHASES = '.length;
  return { phases: JSON.parse(source.slice(jsonStart, end).trim().replace(/;$/, '')), start, end };
}

const curriculum = await fs.readFile(curriculumPath, 'utf8');
const { phases, start, end } = phaseDataFromCurriculum(curriculum);
const liveChapters = new Map((await publishedChapters()).map((chapter) => [chapter.id, chapter]));

for (const live of liveChapters.values()) {
  const phaseNumber = live.id.split('.')[0];
  const phase = phases.find((item) => String(item.id) === phaseNumber);
  if (!phase) {
    console.warn(`Skipping ${live.id}: phase ${phaseNumber} is not in the LMS catalogue.`);
    continue;
  }
  if (!phase.chapters.some((chapter) => String(chapter.id) === live.id)) {
    phase.chapters.push({
      id: live.id,
      title: live.title,
      tags: live.tags || [],
      hours: Number.isFinite(live.hours) ? live.hours : 1,
    });
  }
}

for (const phase of phases) for (const chapter of phase.chapters) {
  const live = liveChapters.get(String(chapter.id));
  if (!live) {
    delete chapter.url; delete chapter.summary; delete chapter.published; delete chapter.presentationUrl; delete chapter.interactiveUrl;
    continue;
  }
  chapter.title = live.title;
  chapter.url = live.url;
  chapter.summary = live.summary;
  chapter.published = true;
  if (Number.isFinite(live.hours)) chapter.hours = live.hours;
  if (live.tags) chapter.tags = live.tags;
  if (live.presentationUrl) chapter.presentationUrl = live.presentationUrl;
  else delete chapter.presentationUrl;
  if (live.interactiveUrl) chapter.interactiveUrl = live.interactiveUrl;
  else delete chapter.interactiveUrl;
}

for (const phase of phases) {
  // Compare chapter ids part by part so 6.10 sorts after 6.9, not next to 6.1.
  const parts = (id) => String(id).split('.').map(Number);
  phase.chapters.sort((left, right) => {
    const [a, b] = [parts(left.id), parts(right.id)];
    for (let i = 0; i < Math.max(a.length, b.length); i += 1) {
      if ((a[i] ?? 0) !== (b[i] ?? 0)) return (a[i] ?? 0) - (b[i] ?? 0);
    }
    return 0;
  });
}

const phasesJson = JSON.stringify(phases, null, 1);
const updatedCurriculum = `${curriculum.slice(0, start)}export const PHASES = ${phasesJson};${curriculum.slice(end)}`;
await fs.writeFile(curriculumPath, updatedCurriculum);
await fs.writeFile(phasesPath, `${phasesJson}\n`);
console.log(`Synced ${liveChapters.size} published chapter${liveChapters.size === 1 ? '' : 's'} into the LMS catalogue.`);

// ---------------------------------------------------------------------------
// Learner-app catalogue: an accurate, compact view of every phase and chapter
// used by the home page, course catalogue and dashboard (src/data/catalog.json).
// Everything is derived from the docs themselves so it never drifts.
const catalogPath = path.join(root, 'src', 'data', 'catalog.json');
const num = (re, src) => { const m = src.match(re); return m ? Number(m[1]) : 0; };
const str = (re, src) => { const m = src.match(re); return m ? m[1] : undefined; };
const phaseDirs = (await fs.readdir(docsDir, { withFileTypes: true }))
  .filter((d) => d.isDirectory() && /^\d{2}-/.test(d.name)).map((d) => d.name).sort();
const catalog = [];
for (const dir of phaseDirs) {
  const phaseNum = Number(dir.slice(0, 2));
  const slug = dir.replace(/^\d{2}-/, '');
  let indexSrc = '';
  for (const n of ['index.md', 'index.mdx']) {
    try { indexSrc = await fs.readFile(path.join(docsDir, dir, n), 'utf8'); break; } catch { /* try next */ }
  }
  const im = frontMatter(indexSrc);
  const body = indexSrc.replace(/^---\r?\n[\s\S]*?\r?\n---\r?\n?/, '');
  const intro = (body.split(/\r?\n\s*\r?\n/).find((b) => b.trim() && !b.trim().startsWith('#') && !b.trim().startsWith('import') && !b.trim().startsWith('<') && !b.trim().startsWith(':::')) || '')
    .replace(/\r?\n/g, ' ').replace(/\[(.*?)\]\([^)]*\)/g, '$1').replace(/\*\*/g, '').trim();
  const deck = str(/pathname:\/\/\/(decks\/[^)#\s]+\.html)/, indexSrc);
  const files = (await walk(path.join(docsDir, dir))).filter((f) => /\.mdx?$/.test(f) && !/index\.mdx?$/.test(f));
  const chapters = [];
  for (const file of files) {
    const src = await fs.readFile(file, 'utf8');
    const meta = frontMatter(src);
    if (!meta.chapter || !meta.title) continue;
    const rel = path.relative(docsDir, file).split(path.sep);
    rel[0] = rel[0].replace(/^\d{2}-/, '');
    rel[rel.length - 1] = rel[rel.length - 1].replace(/\.mdx?$/, '');
    chapters.push({
      id: String(meta.chapter),
      title: meta.title.replace(/\\"/g, '"'),
      url: `/docs/${rel.join('/')}`,
      summary: (meta.lms_summary || '').replace(/\\"/g, '"'),
      level: str(/<LessonHeader[\s\S]*?level="([^"]+)"/, src) || '',
      minutes: num(/<LessonHeader[\s\S]*?minutes=\{(\d+)\}/, src),
      handsOn: num(/<LessonHeader[\s\S]*?handsOn=\{(\d+)\}/, src),
      notebook: str(/<TryIt[^>]*notebook="([^"]+)"/, src) || null,
      quiz: /<Quiz[\s>]/.test(src),
    });
  }
  const parts = (id) => String(id).split('.').map(Number);
  chapters.sort((a, b) => { const [x, y] = [parts(a.id), parts(b.id)]; for (let i = 0; i < Math.max(x.length, y.length); i += 1) { if ((x[i] ?? 0) !== (y[i] ?? 0)) return (x[i] ?? 0) - (y[i] ?? 0); } return 0; });
  const levels = chapters.map((c) => c.level).filter(Boolean);
  const order = ['Beginner', 'Intermediate', 'Advanced'];
  const present = order.filter((l) => levels.includes(l));
  const level = present.length ? (present.length > 1 ? `${present[0]} to ${present[present.length - 1]}` : present[0]) : 'Orientation';
  const curPhase = phases.find((x) => Number(x.num) === phaseNum) || {};
  const title = (im.title || curPhase.title || curPhase.name || slug).replace(/^Phase \d+\s*[—-]\s*/, '');
  const fallbackIntro = (phases.find((x) => Number(x.num) === phaseNum) || {}).intro || '';
  catalog.push({ num: phaseNum, slug, url: indexSrc ? `/docs/${slug}` : (chapters[0] ? chapters[0].url : `/docs/${slug}`), title, intro: intro || fallbackIntro, deck: deck || null, level, levels: present, chapters });
}
await fs.mkdir(path.dirname(catalogPath), { recursive: true });
await fs.writeFile(catalogPath, `${JSON.stringify(catalog, null, 1)}\n`);
console.log(`Wrote learner catalogue: ${catalog.length} phases, ${catalog.reduce((n, p) => n + p.chapters.length, 0)} chapters.`);

