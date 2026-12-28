import React from 'react';
import Link from '@docusaurus/Link';
import useBaseUrl from '@docusaurus/useBaseUrl';
import styles from './Lesson.module.css';

interface Prereq {
  label: string;
  to: string;
}

interface LessonHeaderProps {
  level: 'Beginner' | 'Intermediate' | 'Advanced';
  /** Minutes for the core path, not counting the notebook or Go deeper. */
  minutes: number;
  /** Minutes for the hands-on notebook, if any. */
  handsOn?: number;
  prereqs?: Prereq[];
  objectives: string[];
  /** Site path of this chapter's module in the phase slide deck, e.g. "/decks/phase-1.html#27". */
  slides?: string;
}

/** Top-of-chapter card: what this costs the learner and what they'll get from it. */
export default function LessonHeader({level, minutes, handsOn, prereqs = [], objectives, slides}: LessonHeaderProps): React.JSX.Element {
  const slidesUrl = useBaseUrl(slides ?? '/');
  return (
    <section className={styles.header} aria-label="About this chapter">
      <div className={styles.meta}>
        <span className={styles.pill}>{level}</span>
        <span>⏱ {minutes} min read</span>
        {handsOn ? <span>⌨ {handsOn} min hands-on</span> : null}
        <span>
          {prereqs.length ? 'Before this: ' : 'No prerequisites'}
          {prereqs.map((p, i) => (
            <React.Fragment key={p.to}>
              {i ? ', ' : ''}
              <Link to={p.to}>{p.label}</Link>
            </React.Fragment>
          ))}
        </span>
        {slides ? (
          <a className={styles.slides} href={slidesUrl} target="_blank" rel="noopener noreferrer">
            ▶ Slides for this chapter
          </a>
        ) : null}
      </div>
      <p className={styles.objTitle}>By the end of this chapter you can:</p>
      <ul className={styles.objectives}>
        {objectives.map((o) => (
          <li key={o}>{o}</li>
        ))}
      </ul>
    </section>
  );
}
