import raw from '@site/src/data/catalog.json';
import type {Snapshot} from './progress';

export type Chapter = {
  id: string; title: string; url: string; summary: string; level: string;
  minutes: number; handsOn: number; notebook: string | null; quiz: boolean;
};
export type Phase = {num: number; slug: string; url: string; title: string; intro: string; deck: string | null; level: string; levels: string[]; chapters: Chapter[]};

export const PHASES = raw as Phase[];
export const ALL_CHAPTERS: Chapter[] = PHASES.flatMap((p) => p.chapters);
export const CHAPTER_BY_ID = new Map(ALL_CHAPTERS.map((c) => [c.id, c]));
export const CHAPTER_BY_URL = new Map(ALL_CHAPTERS.map((c) => [c.url, c]));

/** Orientation pages have no timed lesson header: count them as 10 minutes. */
export const chapterMinutes = (c: Chapter) => (c.minutes + c.handsOn) || 10;
export const phaseMinutes = (p: Phase) => p.chapters.reduce((n, c) => n + chapterMinutes(c), 0);
export const TOTAL_MINUTES = PHASES.reduce((n, p) => n + phaseMinutes(p), 0);
export const NOTEBOOKS = ALL_CHAPTERS.filter((c) => c.notebook).length;
export const DECKS = PHASES.filter((p) => p.deck).length;

export const hours = (minutes: number) => (minutes < 90 ? `${minutes} min` : `${Math.round(minutes / 6) / 10} h`);
export const phaseOf = (chapterId: string) => Number(chapterId.split('.')[0]);

export type Track = {id: string; name: string; who: string; phases: number[]};
export const TRACKS: Track[] = [
  {id: 'foundations', name: 'Foundations', who: 'New to AI: from what machine learning is to building with LLMs.', phases: [0, 1, 2, 3, 4, 5, 6, 18]},
  {id: 'builder', name: 'Agent Builder', who: 'Some LLM experience: build, evaluate and ship agents.', phases: [0, 5, 6, 7, 8, 9, 10, 11, 12, 18]},
  {id: 'architect', name: 'Enterprise Architect', who: 'Building agentic systems: platforms, governance and regulated domains.', phases: [0, 10, 11, 12, 14, 15, 16, 17, 18]},
  {id: 'everything', name: 'Complete program', who: 'Every phase, in order.', phases: PHASES.map((p) => p.num)},
];

export function phaseProgress(p: Phase, s: Snapshot) {
  const done = p.chapters.filter((c) => s.completed.includes(c.id)).length;
  return {done, total: p.chapters.length, pct: p.chapters.length ? Math.round((100 * done) / p.chapters.length) : 0,
    next: p.chapters.find((c) => !s.completed.includes(c.id)) || null};
}

export function trackChapters(t: Track): Chapter[] {
  return PHASES.filter((p) => t.phases.includes(p.num)).flatMap((p) => p.chapters);
}
