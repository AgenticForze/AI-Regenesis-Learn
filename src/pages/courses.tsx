import React, {useMemo, useState} from 'react';
import Layout from '@theme/Layout';
import Link from '@docusaurus/Link';
import useBaseUrl from '@docusaurus/useBaseUrl';
import {PHASES, TRACKS, phaseMinutes, chapterMinutes, hours, phaseProgress, type Phase} from '@site/src/lib/catalog';
import {useProgress} from '@site/src/lib/progress';
import s from '@site/src/css/learn.module.css';

const LEVELS = ['All levels', 'Beginner', 'Intermediate', 'Advanced'];

function CourseCard({p}: {p: Phase}) {
  const prog = useProgress();
  const [open, setOpen] = useState(false);
  const pp = phaseProgress(p, prog);
  const deckUrl = useBaseUrl(p.deck ? `/${p.deck}` : '/');
  const notebooks = p.chapters.filter((c) => c.notebook).length;
  const cta = pp.done === 0 ? 'Start' : pp.next ? 'Continue' : 'Review';
  const target = pp.next ? pp.next.url : p.chapters[0]?.url || p.url;
  return (
    <article className={`${s.card} ${s.courseCard}`}>
      <div className={s.courseTop}>
        <span className={s.phaseNum}>Phase {p.num}</span>
        {pp.done === pp.total && pp.total > 0 ? <span className={`${s.badge} ${s.badgeGreen}`}>Completed</span>
          : <span className={s.badge}>{p.level}</span>}
      </div>
      <h2 className={s.courseTitle}><Link to={p.url}>{p.title}</Link></h2>
      <p className={s.intro}>{p.intro}</p>
      <ul className={s.facts}>
        <li>{p.chapters.length} chapters</li>
        <li>{hours(phaseMinutes(p))}</li>
        {notebooks ? <li>{notebooks} notebooks</li> : null}
        {p.deck ? <li>Slide deck</li> : null}
      </ul>
      <div>
        <div className={s.progressLine}><span>{pp.done} of {pp.total} done</span><span>{pp.pct}%</span></div>
        <div className={s.track} role="progressbar" aria-valuenow={pp.pct} aria-valuemin={0} aria-valuemax={100} aria-label={`Phase ${p.num} progress`}>
          <div className={`${s.fill} ${pp.pct === 100 ? s.fillDone : ''}`} style={{width: `${pp.pct}%`}} />
        </div>
      </div>
      <div className={s.row}>
        <Link className={`${s.btn} ${s.btnSmall}`} to={target}>{cta}</Link>
        <Link className={`${s.btnGhost} ${s.btnSmall}`} to={p.url}>Overview</Link>
        {p.deck ? <a className={`${s.btnGhost} ${s.btnSmall}`} href={deckUrl} target="_blank" rel="noopener noreferrer">Slides</a> : null}
      </div>
      <button type="button" className={s.toggle} aria-expanded={open} onClick={() => setOpen(!open)}>
        {open ? 'Hide chapters' : 'Show chapters'}
      </button>
      {open ? (
        <ul className={s.chapterList}>
          {p.chapters.map((c) => (
            <li key={c.id}>
              {prog.completed.includes(c.id) ? <span className={s.check} aria-label="completed">✓</span> : <span className={s.dot} aria-hidden="true" />}
              <Link to={c.url}>{c.id} {c.title}</Link>
              <span className={s.muted}>{chapterMinutes(c)} min</span>
            </li>
          ))}
        </ul>
      ) : null}
    </article>
  );
}

export default function Courses(): React.JSX.Element {
  const [q, setQ] = useState('');
  const [level, setLevel] = useState('All levels');
  const [track, setTrack] = useState('everything');
  const list = useMemo(() => {
    const t = TRACKS.find((x) => x.id === track)!;
    const needle = q.trim().toLowerCase();
    return PHASES.filter((p) => t.phases.includes(p.num))
      .filter((p) => level === 'All levels' || p.levels.includes(level))
      .filter((p) => !needle || `${p.title} ${p.intro} ${p.chapters.map((c) => c.title).join(' ')}`.toLowerCase().includes(needle));
  }, [q, level, track]);

  return (
    <Layout title="Courses" description="Browse all 19 phases of Regenesis Learn: from AI foundations to production agentic AI in finance, healthcare and telecom.">
      <main className={s.page}>
        <div className={s.pageHead}>
          <div>
            <p className={s.kicker}>Course catalog</p>
            <h1 className={s.h1}>Courses</h1>
            <p className={s.lead}>Each phase is a short course with chapters, Colab notebooks, quizzes and one slide deck. Start anywhere; your progress saves in this browser.</p>
          </div>
          <Link className={s.btnGhost} to="/dashboard">My learning →</Link>
        </div>

        <div className={s.row} style={{marginBottom: '0.9rem'}}>
          <label htmlFor="course-search" className="sr-only" style={{position: 'absolute', left: '-9999px'}}>Search courses</label>
          <input id="course-search" className={s.input} type="search" placeholder="Search courses and chapters" value={q} onChange={(e) => setQ(e.target.value)} />
          <label className={s.muted} htmlFor="course-track">Track</label>
          <select id="course-track" className={s.select} value={track} onChange={(e) => setTrack(e.target.value)}>
            {TRACKS.map((t) => <option key={t.id} value={t.id}>{t.name}</option>)}
          </select>
        </div>
        <div className={s.row} role="group" aria-label="Filter by level" style={{marginBottom: '1.5rem'}}>
          {LEVELS.map((l) => (
            <button key={l} type="button" className={`${s.chip} ${level === l ? s.chipOn : ''}`} aria-pressed={level === l} onClick={() => setLevel(l)}>{l}</button>
          ))}
          <span className={s.muted} aria-live="polite">{list.length} of {PHASES.length} courses</span>
        </div>

        {list.length ? (
          <div className={s.grid3}>{list.map((p) => <CourseCard key={p.num} p={p} />)}</div>
        ) : (
          <div className={s.empty}><p>No courses match. Try another word or clear the filters.</p></div>
        )}
      </main>
    </Layout>
  );
}
