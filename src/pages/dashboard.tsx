import React, {useRef, useState} from 'react';
import Layout from '@theme/Layout';
import Link from '@docusaurus/Link';
import {
  PHASES, TRACKS, ALL_CHAPTERS, CHAPTER_BY_ID, chapterMinutes, hours, phaseProgress, trackChapters,
} from '@site/src/lib/catalog';
import {useProgress, setPlan, exportProgress, importProgress, resetProgress} from '@site/src/lib/progress';
import s from '@site/src/css/learn.module.css';

function Ring({pct}: {pct: number}) {
  const r = 40, c = 2 * Math.PI * r;
  return (
    <svg className={s.ring} viewBox="0 0 92 92" role="img" aria-label={`${pct}% complete`}>
      <circle cx="46" cy="46" r={r} fill="none" stroke="rgba(233,233,237,0.1)" strokeWidth="9" />
      {pct > 0 ? <circle cx="46" cy="46" r={r} fill="none" stroke="#b5abfc" strokeWidth="9" strokeLinecap="round"
        strokeDasharray={`${(c * pct) / 100} ${c}`} transform="rotate(-90 46 46)" /> : null}
      <text x="46" y="51" textAnchor="middle" fill="#e9e9ed" fontSize="17" fontWeight="700">{pct}%</text>
    </svg>
  );
}

const fmtDate = (d: Date) => d.toLocaleDateString(undefined, {day: 'numeric', month: 'short', year: 'numeric'});

export default function Dashboard(): React.JSX.Element {
  const p = useProgress();
  const fileRef = useRef<HTMLInputElement>(null);
  const [msg, setMsg] = useState('');

  const trackId = p.plan?.track || 'builder';
  const hpw = p.plan?.hoursPerWeek || 4;
  const track = TRACKS.find((t) => t.id === trackId) || TRACKS[1];
  const tChapters = trackChapters(track);
  const tDone = tChapters.filter((c) => p.completed.includes(c.id));
  const tPct = tChapters.length ? Math.round((100 * tDone.length) / tChapters.length) : 0;
  const remainingMin = tChapters.filter((c) => !p.completed.includes(c.id)).reduce((n, c) => n + chapterMinutes(c), 0);
  const weeks = Math.ceil(remainingMin / 60 / hpw);
  const finish = new Date(Date.now() + weeks * 7 * 86400000);

  const totalDone = ALL_CHAPTERS.filter((c) => p.completed.includes(c.id)).length;
  const overallPct = Math.round((100 * totalDone) / ALL_CHAPTERS.length);
  const quizzes = Object.entries(p.quiz).filter(([id]) => CHAPTER_BY_ID.has(id));
  const avgQuiz = quizzes.length ? Math.round((100 * quizzes.reduce((n, [, q]) => n + q.best / (q.total || 1), 0)) / quizzes.length) : null;

  const nextInTrack = tChapters.find((c) => !p.completed.includes(c.id));
  const resume = p.last && !p.completed.includes(p.last.id) ? CHAPTER_BY_ID.get(p.last.id) : nextInTrack;
  const recent = Object.entries(p.completedAt).filter(([id]) => CHAPTER_BY_ID.has(id))
    .sort((a, b) => b[1].localeCompare(a[1])).slice(0, 6);
  const isNew = totalDone === 0 && !p.last;

  const choose = (id: string) => setPlan({track: id, hoursPerWeek: hpw, startedAt: p.plan?.startedAt || new Date().toISOString()});
  const setHours = (h: number) => setPlan({track: trackId, hoursPerWeek: h, startedAt: p.plan?.startedAt || new Date().toISOString()});

  const download = () => {
    const blob = new Blob([exportProgress()], {type: 'application/json'});
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = 'regenesis-learn-progress.json';
    a.click();
    URL.revokeObjectURL(a.href);
    setMsg('Progress file downloaded.');
  };
  const upload = async (f: File | undefined) => {
    if (!f) return;
    setMsg(importProgress(await f.text()) ? 'Progress restored.' : 'That file is not a Regenesis Learn progress file.');
  };
  const reset = () => {
    if (window.confirm('Clear all progress, quiz scores and your plan in this browser? This cannot be undone.')) {
      resetProgress();
      setMsg('Progress cleared.');
    }
  };

  return (
    <Layout title="My learning" description="Your Regenesis Learn dashboard: progress, quiz scores, learning plan and where to continue.">
      <main className={s.page}>
        <div className={s.pageHead}>
          <div>
            <p className={s.kicker}>Dashboard</p>
            <h1 className={s.h1}>{isNew ? 'Welcome to Regenesis Learn' : 'My learning'}</h1>
            <p className={s.lead}>
              {isNew ? 'Pick a track and a weekly pace below, then start your first chapter. Progress saves automatically in this browser; no account needed.'
                : 'Your progress, scores and plan. Saved in this browser only.'}
            </p>
          </div>
          <Link className={s.btnGhost} to="/courses">Browse courses →</Link>
        </div>

        <div className={s.grid4}>
          <div className={s.card}>
            <p className={s.cardTitle}>{p.last && resume?.id === p.last.id ? 'Continue where you left off' : 'Up next'}</p>
            {resume ? (
              <>
                <div style={{fontWeight: 600, lineHeight: 1.35}}>{resume.id} {resume.title}</div>
                <div className={s.muted}>{chapterMinutes(resume)} min · Phase {resume.id.split('.')[0]}</div>
                <div><Link className={`${s.btn} ${s.btnSmall}`} to={resume.url}>{p.last ? 'Resume' : 'Start'}</Link></div>
              </>
            ) : <div className={s.muted}>You have finished this track. Choose another below.</div>}
          </div>
          <div className={s.card}>
            <p className={s.cardTitle}>Overall progress</p>
            <div className={s.ringRow}>
              <Ring pct={overallPct} />
              <div><div className={s.big}>{totalDone}</div><div className={s.muted}>of {ALL_CHAPTERS.length} chapters</div></div>
            </div>
          </div>
          <div className={s.card}>
            <p className={s.cardTitle}>Quizzes</p>
            <div className={s.big}>{quizzes.length}</div>
            <div className={s.muted}>{avgQuiz === null ? 'Take a chapter quiz to see your scores.' : `taken · average best score ${avgQuiz}%`}</div>
          </div>
          <div className={s.card}>
            <p className={s.cardTitle}>{track.name} track</p>
            <div className={s.big}>{tPct}%</div>
            <div className={s.track}><div className={`${s.fill} ${tPct === 100 ? s.fillDone : ''}`} style={{width: `${tPct}%`}} /></div>
            <div className={s.muted}>{remainingMin ? `${hours(remainingMin)} left · about ${weeks} week${weeks === 1 ? '' : 's'} at ${hpw} h/week · finish around ${fmtDate(finish)}` : 'Track complete.'}</div>
          </div>
        </div>

        <section className={s.section} aria-labelledby="plan-h">
          <div className={s.pageHead} style={{marginBottom: '1rem'}}>
            <h2 className={s.h2} id="plan-h" style={{margin: 0}}>Your plan</h2>
            <div className={s.row}>
              <label htmlFor="hpw" className={s.muted}>Hours per week</label>
              <select id="hpw" className={s.select} value={hpw} onChange={(e) => setHours(Number(e.target.value))}>
                {[2, 3, 4, 6, 8, 10, 15].map((h) => <option key={h} value={h}>{h}</option>)}
              </select>
            </div>
          </div>
          <div className={s.grid4} role="radiogroup" aria-label="Learning track">
            {TRACKS.map((t) => {
              const ch = trackChapters(t);
              const mins = ch.reduce((n, c) => n + chapterMinutes(c), 0);
              const on = t.id === trackId;
              return (
                <button key={t.id} type="button" role="radio" aria-checked={on} onClick={() => choose(t.id)}
                  className={`${s.card} ${s.trackCard} ${on ? s.trackCardOn : ''}`}>
                  <span style={{fontWeight: 700}}>{t.name}{on ? ' ✓' : ''}</span>
                  <span className={s.muted} style={{opacity: 0.85}}>{t.who}</span>
                  <span className={s.muted}>{t.phases.length} phases · {ch.length} chapters · {hours(mins)}</span>
                </button>
              );
            })}
          </div>
        </section>

        <section className={s.section} aria-labelledby="phases-h">
          <h2 className={s.h2} id="phases-h">Phases in your track</h2>
          <div className={s.card} style={{padding: '0.4rem 1.3rem'}}>
            {PHASES.filter((ph) => track.phases.includes(ph.num)).map((ph) => {
              const pp = phaseProgress(ph, p);
              return (
                <div key={ph.num} className={s.phaseRow}>
                  <div>
                    <h3><Link to={ph.url}>Phase {ph.num} · {ph.title}</Link></h3>
                    <div className={s.muted}>{pp.next ? <>Next: <Link to={pp.next.url}>{pp.next.id} {pp.next.title}</Link></> : 'All chapters complete'}</div>
                  </div>
                  <div>
                    <div className={s.progressLine}><span>{pp.done}/{pp.total}</span><span>{pp.pct}%</span></div>
                    <div className={s.track}><div className={`${s.fill} ${pp.pct === 100 ? s.fillDone : ''}`} style={{width: `${pp.pct}%`}} /></div>
                  </div>
                  <Link className={`${s.btnGhost} ${s.btnSmall}`} to={pp.next ? pp.next.url : ph.url} aria-label={`${pp.done ? 'Continue' : 'Start'} phase ${ph.num}`}>
                    {pp.done === 0 ? 'Start' : pp.next ? 'Continue' : 'Review'}
                  </Link>
                </div>
              );
            })}
          </div>
        </section>

        <div className={`${s.grid2} ${s.section}`}>
          <section className={s.card} aria-labelledby="recent-h">
            <h2 className={s.cardTitle} id="recent-h">Recently completed</h2>
            {recent.length ? (
              <ul className={s.activity}>
                {recent.map(([id, at]) => {
                  const c = CHAPTER_BY_ID.get(id)!;
                  return <li key={id}><Link to={c.url}>{c.id} {c.title}</Link><span className={s.muted}>{fmtDate(new Date(at))}</span></li>;
                })}
              </ul>
            ) : <p className={s.muted}>Chapters you complete appear here. Use “Mark chapter complete” at the end of a chapter, or pass its quiz.</p>}
          </section>
          <section className={s.card} aria-labelledby="data-h">
            <h2 className={s.cardTitle} id="data-h">Your data</h2>
            <p className={s.muted} style={{margin: 0}}>
              Progress is stored only in this browser. Download a backup to move it to another device or browser. See the <Link to="/privacy">privacy note</Link>.
            </p>
            <div className={s.row}>
              <button type="button" className={`${s.btnGhost} ${s.btnSmall}`} onClick={download}>Download backup</button>
              <button type="button" className={`${s.btnGhost} ${s.btnSmall}`} onClick={() => fileRef.current?.click()}>Restore from file</button>
              <button type="button" className={`${s.btnGhost} ${s.btnSmall}`} onClick={reset}>Reset progress</button>
              <input ref={fileRef} type="file" accept="application/json,.json" hidden onChange={(e) => upload(e.target.files?.[0])} />
            </div>
            <p className={s.muted} role="status" aria-live="polite" style={{margin: 0, minHeight: '1.2em'}}>{msg}</p>
          </section>
        </div>
      </main>
    </Layout>
  );
}
