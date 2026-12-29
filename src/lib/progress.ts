/**
 * Learner progress, stored only in this browser (localStorage). No accounts, no server.
 *
 * Keys are shared with existing parts of the site so earlier progress is kept:
 *  - rgl.nocturne.v1  { progress: string[] }  completed chapter ids (also written by <Quiz>)
 *  - rgl.quiz.v1      { [chapter]: {best, total, at} }  best quiz scores (written by <Quiz>)
 *  - rgl.learner.v1   { visits, last, plan, completedAt }  learner-app state
 */
import {useSyncExternalStore} from 'react';

const LMS_KEY = 'rgl.nocturne.v1';
const QUIZ_KEY = 'rgl.quiz.v1';
const APP_KEY = 'rgl.learner.v1';

export type QuizScore = {best: number; total: number; at: string};
export type Plan = {track: string; hoursPerWeek: number; startedAt: string};
export type LastVisit = {id: string; title: string; url: string; at: string};
export type Snapshot = {
  completed: string[];
  completedAt: Record<string, string>;
  quiz: Record<string, QuizScore>;
  visits: Record<string, string>;
  last: LastVisit | null;
  plan: Plan | null;
};

const EMPTY: Snapshot = {completed: [], completedAt: {}, quiz: {}, visits: {}, last: null, plan: null};

function read(key: string): any {
  try {
    return JSON.parse(window.localStorage.getItem(key) || 'null');
  } catch {
    return null;
  }
}

function write(key: string, value: unknown) {
  try {
    window.localStorage.setItem(key, JSON.stringify(value));
  } catch {
    /* storage unavailable (private mode or full): the site still works without saving */
  }
}

let cache: Snapshot | null = null;
const listeners = new Set<() => void>();

function load(): Snapshot {
  if (typeof window === 'undefined') return EMPTY;
  const lms = read(LMS_KEY) || {};
  const app = read(APP_KEY) || {};
  return {
    completed: Array.isArray(lms.progress) ? lms.progress.map(String) : [],
    completedAt: app.completedAt || {},
    quiz: read(QUIZ_KEY) || {},
    visits: app.visits || {},
    last: app.last || null,
    plan: app.plan || null,
  };
}

function emit() {
  cache = load();
  listeners.forEach((l) => l());
}

function subscribe(listener: () => void) {
  listeners.add(listener);
  const onStorage = (e: StorageEvent) => {
    if (!e.key || [LMS_KEY, QUIZ_KEY, APP_KEY].includes(e.key)) emit();
  };
  window.addEventListener('storage', onStorage);
  window.addEventListener('rgl-progress', emit);
  return () => {
    listeners.delete(listener);
    window.removeEventListener('storage', onStorage);
    window.removeEventListener('rgl-progress', emit);
  };
}

export function getSnapshot(): Snapshot {
  if (typeof window === 'undefined') return EMPTY;
  if (!cache) cache = load();
  return cache;
}

/** React hook: re-renders when progress changes in this tab or another. Empty during SSR. */
export function useProgress(): Snapshot {
  return useSyncExternalStore(subscribe, getSnapshot, () => EMPTY);
}

function saveApp(patch: Partial<Pick<Snapshot, 'completedAt' | 'visits' | 'last' | 'plan'>>) {
  const app = read(APP_KEY) || {};
  write(APP_KEY, {...app, ...patch});
}

/** Notify all hooks (also used by <Quiz> after it saves a score). */
export function notifyProgress() {
  if (typeof window !== 'undefined') window.dispatchEvent(new Event('rgl-progress'));
}

export function setCompleted(id: string, done: boolean) {
  const lms = read(LMS_KEY) || {cart: [], progress: [], enrolled: [], hpw: 6};
  const list: string[] = Array.isArray(lms.progress) ? lms.progress.map(String) : [];
  const next = done ? Array.from(new Set([...list, id])) : list.filter((x) => x !== id);
  write(LMS_KEY, {...lms, progress: next});
  const completedAt = {...(read(APP_KEY)?.completedAt || {})};
  if (done) completedAt[id] = completedAt[id] || new Date().toISOString();
  else delete completedAt[id];
  saveApp({completedAt});
  notifyProgress();
}

export function recordVisit(v: Omit<LastVisit, 'at'>) {
  const at = new Date().toISOString();
  const visits = {...(read(APP_KEY)?.visits || {}), [v.id]: at};
  saveApp({visits, last: {...v, at}});
  notifyProgress();
}

export function setPlan(plan: Plan | null) {
  saveApp({plan});
  notifyProgress();
}

export function exportProgress(): string {
  return JSON.stringify({format: 'regenesis-learn-progress', version: 1, exportedAt: new Date().toISOString(),
    [LMS_KEY]: read(LMS_KEY), [QUIZ_KEY]: read(QUIZ_KEY), [APP_KEY]: read(APP_KEY)}, null, 2);
}

export function importProgress(text: string): boolean {
  try {
    const data = JSON.parse(text);
    if (data?.format !== 'regenesis-learn-progress') return false;
    for (const k of [LMS_KEY, QUIZ_KEY, APP_KEY]) if (data[k]) write(k, data[k]);
    notifyProgress();
    return true;
  } catch {
    return false;
  }
}

export function resetProgress() {
  try {
    const lms = read(LMS_KEY);
    if (lms) write(LMS_KEY, {...lms, progress: []});
    window.localStorage.removeItem(QUIZ_KEY);
    window.localStorage.removeItem(APP_KEY);
  } catch {
    /* ignore */
  }
  notifyProgress();
}
