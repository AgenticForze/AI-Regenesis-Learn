import React from 'react';
import styles from './Lesson.module.css';

const REPO = 'AgenticForze/AI-Regenesis-Learn';

interface TryItProps {
  /** Path inside the repo, e.g. "notebooks/phase-1/1-4-overfitting.ipynb". */
  notebook: string;
  minutes: number;
  title: string;
  children?: React.ReactNode;
}

/** Hands-on card: opens the chapter's notebook in Google Colab (free, nothing to install). */
export default function TryIt({notebook, minutes, title, children}: TryItProps): React.JSX.Element {
  const colab = `https://colab.research.google.com/github/${REPO}/blob/main/${notebook}`;
  const github = `https://github.com/${REPO}/blob/main/${notebook}`;
  return (
    <section className={styles.tryit} aria-label="Hands-on exercise">
      <div className={styles.tryHead}>
        <div>
          <p className={styles.tryKicker}>Hands-on · about {minutes} minutes · runs free in your browser</p>
          <p className={styles.tryTitle}>{title}</p>
        </div>
        <div className={styles.tryLinks}>
          <a className={styles.colab} href={colab} target="_blank" rel="noopener noreferrer">
            ▶ Open in Colab
          </a>
          <a className={styles.gh} href={github} target="_blank" rel="noopener noreferrer">
            View on GitHub
          </a>
        </div>
      </div>
      {children ? <div className={styles.tryBody}>{children}</div> : null}
    </section>
  );
}
