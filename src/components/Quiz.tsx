import React, {useEffect, useState} from 'react';
import styles from './Quiz.module.css';

/**
 * Quiz — scored multiple-choice check at the end of a chapter.
 *
 * Feedback and the explanation appear as soon as an option is picked.
 * Passing (4 of 5 by default) marks the chapter complete in the learner's
 * Regenesis Learn progress, which the LMS reads from the same browser
 * storage, so the course dashboard shows it too. Nothing leaves the browser.
 */

export interface QuizQuestion {
  q: string;
  options: string[];
  /** Index of the correct option. */
  answer: number;
  why: string;
}

interface QuizProps {
  chapter: string;
  questions: QuizQuestion[];
  passMark?: number;
}

const LMS_KEY = 'rgl.nocturne.v1';
const QUIZ_KEY = 'rgl.quiz.v1';

function readJSON(key: string): any {
  try {
    return JSON.parse(window.localStorage.getItem(key) || 'null');
  } catch {
    return null;
  }
}

function writeJSON(key: string, value: unknown) {
  try {
    window.localStorage.setItem(key, JSON.stringify(value));
  } catch {
    /* storage can be unavailable (private mode); the quiz still works */
  }
}

function markComplete(chapter: string, score: number, total: number) {
  const quiz = readJSON(QUIZ_KEY) || {};
  const prev = quiz[chapter];
  quiz[chapter] = {best: Math.max(score, prev?.best ?? 0), total, at: new Date().toISOString()};
  writeJSON(QUIZ_KEY, quiz);
  const lms = readJSON(LMS_KEY) || {cart: [], progress: [], enrolled: [], hpw: 6, target: 'agent-developer'};
  const progress: string[] = Array.isArray(lms.progress) ? lms.progress : [];
  if (!progress.includes(chapter)) {
    lms.progress = progress.concat([chapter]);
    writeJSON(LMS_KEY, lms);
  }
}

export default function Quiz({chapter, questions, passMark = 4}: QuizProps): React.JSX.Element {
  const [picked, setPicked] = useState<(number | null)[]>(() => questions.map(() => null));
  const [best, setBest] = useState<number | null>(null);

  useEffect(() => {
    const quiz = readJSON(QUIZ_KEY);
    if (quiz?.[chapter]) setBest(quiz[chapter].best);
  }, [chapter]);

  const answered = picked.filter((p) => p !== null).length;
  const score = picked.reduce<number>((acc, p, i) => acc + (p === questions[i].answer ? 1 : 0), 0);
  const done = answered === questions.length;
  const passed = done && score >= passMark;

  useEffect(() => {
    if (done) {
      if (score >= passMark) markComplete(chapter, score, questions.length);
      setBest((b) => Math.max(b ?? 0, score));
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [done]);

  const choose = (qi: number, oi: number) => {
    if (picked[qi] !== null) return;
    setPicked((p) => p.map((v, i) => (i === qi ? oi : v)));
  };

  const reset = () => setPicked(questions.map(() => null));

  return (
    <div className={styles.wrapper}>
      <div className={styles.top}>
        <span>
          {answered} of {questions.length} answered
          {answered > 0 ? ` · ${score} correct` : ''}
        </span>
        {best !== null ? (
          <span className={styles.best}>
            Best score: {best}/{questions.length}
          </span>
        ) : null}
      </div>
      <ol className={styles.list}>
        {questions.map((q, qi) => {
          const p = picked[qi];
          return (
            <li key={qi} className={styles.item}>
              <p className={styles.q}>{q.q}</p>
              <div className={styles.options} role="group" aria-label={`Question ${qi + 1}`}>
                {q.options.map((o, oi) => {
                  let cls = styles.opt;
                  if (p !== null) {
                    if (oi === q.answer) cls = styles.optRight;
                    else if (oi === p) cls = styles.optWrong;
                    else cls = styles.optDim;
                  }
                  return (
                    <button key={oi} type="button" className={cls} onClick={() => choose(qi, oi)} disabled={p !== null}>
                      <span className={styles.letter}>{String.fromCharCode(65 + oi)}</span>
                      <span>{o}</span>
                    </button>
                  );
                })}
              </div>
              {p !== null ? (
                <p className={p === q.answer ? styles.whyRight : styles.whyWrong} role="status">
                  <strong>{p === q.answer ? 'Correct. ' : 'Not quite. '}</strong>
                  {q.why}
                </p>
              ) : null}
            </li>
          );
        })}
      </ol>
      {done ? (
        <div className={passed ? styles.resultPass : styles.resultTry}>
          <p>
            <strong>
              You scored {score} out of {questions.length}.
            </strong>{' '}
            {passed
              ? 'Chapter marked complete in your Regenesis Learn progress.'
              : `You need ${passMark} to complete the chapter. Reread the explanations above, then try again.`}
          </p>
          <button type="button" className={styles.retry} onClick={reset}>
            Try again
          </button>
        </div>
      ) : null}
    </div>
  );
}
