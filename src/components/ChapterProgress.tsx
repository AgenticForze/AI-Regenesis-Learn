import React from 'react';
import Link from '@docusaurus/Link';
import {useProgress, setCompleted} from '@site/src/lib/progress';
import {CHAPTER_BY_ID, PHASES, phaseOf, phaseProgress} from '@site/src/lib/catalog';
import styles from './ChapterProgress.module.css';

/** Shown at the end of every chapter: mark complete, quiz score and phase progress. */
export default function ChapterProgress({chapterId}: {chapterId: string}): React.JSX.Element | null {
  const s = useProgress();
  const chapter = CHAPTER_BY_ID.get(chapterId);
  const phase = PHASES.find((p) => p.num === phaseOf(chapterId));
  if (!chapter || !phase) return null;
  const done = s.completed.includes(chapterId);
  const quiz = s.quiz[chapterId];
  const pp = phaseProgress(phase, s);
  const idx = phase.chapters.findIndex((c) => c.id === chapterId);
  const following = phase.chapters.slice(idx + 1).find((c) => !s.completed.includes(c.id));

  return (
    <section className={styles.bar} aria-label="Your progress">
      <div className={styles.left}>
        <button
          type="button"
          className={done ? `${styles.btn} ${styles.done}` : styles.btn}
          aria-pressed={done}
          onClick={() => setCompleted(chapterId, !done)}>
          <span aria-hidden="true" className={styles.tick}>{done ? '✓' : ''}</span>
          {done ? 'Completed' : 'Mark chapter complete'}
        </button>
        <span className={styles.meta}>
          {quiz ? `Best quiz score ${quiz.best}/${quiz.total}` : chapter.quiz ? 'Passing the quiz also completes the chapter' : ''}
        </span>
      </div>
      <div className={styles.right}>
        <div className={styles.phaseLine}>
          <span>Phase {phase.num}: {pp.done} of {pp.total} chapters</span>
          <span className={styles.pct}>{pp.pct}%</span>
        </div>
        <div className={styles.track} role="progressbar" aria-valuenow={pp.pct} aria-valuemin={0} aria-valuemax={100} aria-label={`Phase ${phase.num} progress`}>
          <div className={styles.fill} style={{width: `${pp.pct}%`}} />
        </div>
        <div className={styles.links}>
          <Link to="/dashboard">My learning</Link>
          {done && following ? <Link to={following.url}>Next up: {following.id} {following.title} →</Link> : null}
        </div>
      </div>
    </section>
  );
}
