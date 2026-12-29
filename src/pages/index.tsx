import React from 'react';
import Layout from '@theme/Layout';
import Link from '@docusaurus/Link';
import {useHistory} from '@docusaurus/router';
import useBaseUrl from '@docusaurus/useBaseUrl';
import {PHASES, ALL_CHAPTERS, TRACKS, TOTAL_MINUTES, NOTEBOOKS, DECKS, CHAPTER_BY_ID, trackChapters, chapterMinutes, hours} from '@site/src/lib/catalog';
import {useProgress, setPlan} from '@site/src/lib/progress';
import s from '@site/src/css/learn.module.css';
import h from './index.module.css';

const STEPS = [
  {n: '01', t: 'Read', d: 'Each chapter opens with a one-minute summary and an interactive diagram you can step through, then a worked example.'},
  {n: '02', t: 'Practice', d: 'Open the chapter’s notebook in Google Colab. It runs in the browser, with no installs, GPU or API key.'},
  {n: '03', t: 'Present', d: 'Every phase has one interactive slide deck with presenter notes, ready for study groups and team training.'},
  {n: '04', t: 'Check and track', d: 'Take the scored quiz, mark chapters complete and follow your plan on your dashboard.'},
];

const GROUPS = [
  {name: 'Foundations', range: [0, 4], d: 'Machine learning, deep learning, language models and generative AI.'},
  {name: 'Build with LLMs', range: [5, 7], d: 'Prompting and LLM apps, retrieval (RAG), fine-tuning and alignment.'},
  {name: 'Agents', range: [8, 12], d: 'Agent foundations, frameworks, architectures, multi-agent systems, MCP and A2A.'},
  {name: 'Production and enterprise', range: [13, 15], d: 'Your own models, hyperscaler platforms, AgentOps, security and governance.'},
  {name: 'Domains and frontier', range: [16, 17], d: 'Finance, healthcare and telecom deep dives; where agents are heading.'},
  {name: 'Capstone', range: [18, 18], d: 'Production readiness, evals, the forward deployed engineer and your capstone.'},
];

const DOMAINS = [
  {t: 'Financial services', items: ['Research copilot with number checks', 'Underwriting with adverse-action reasons', 'Fraud investigation and surveillance'], to: '/docs/domain-deep-dives/finance'},
  {t: 'Healthcare', items: ['Ambient scribe with faithfulness checks', 'Prior authorization (CMS-0057-F)', 'Care coordination and trial matching'], to: '/docs/domain-deep-dives/healthcare'},
  {t: 'Telecom', items: ['AIOps toward autonomous networks', 'TM Forum Open APIs and CAMARA', 'Network slices and SLA guards'], to: '/docs/domain-deep-dives/telecom'},
];

const FAQ = [
  ['Is it free?', 'Yes. All chapters, notebooks and decks are free and open source. Content is licensed CC BY-SA 4.0.'],
  ['Do I need an account?', 'No. Your progress, quiz scores and plan are saved in your browser. You can download a backup from your dashboard and restore it on another device.'],
  ['What do I need to install?', 'Nothing. Chapters read in the browser and notebooks open in Google Colab with synthetic data, so no GPU or API keys are needed.'],
  ['Who is it for?', 'Engineers, data scientists, architects and technical leaders, especially in finance, healthcare and telecom, who need AI that holds up in production.'],
  ['How long does it take?', `The whole program is about ${Math.round(TOTAL_MINUTES / 60)} hours. Most learners follow one track at 3 to 6 hours a week.`],
  ['Is the content current?', 'Chapters that depend on fast-changing facts (regulations, platforms, certifications) carry dates and sources, and are reviewed quarterly.'],
];

function HeroPreview() {
  const p = useProgress();
  const last = p.last ? CHAPTER_BY_ID.get(p.last.id) : null;
  const sample = last || CHAPTER_BY_ID.get('6.4')!;
  const done = ALL_CHAPTERS.filter((c) => p.completed.includes(c.id)).length;
  return (
    <div className={h.preview} aria-hidden="true">
      <div className={h.previewHead}><span className={h.dots}><i /><i /><i /></span><span>{last || done ? 'My learning' : 'My learning · preview'}</span></div>
      <div className={h.previewBody}>
        <div className={h.pLabel}>{last ? 'Continue where you left off' : 'Up next'}</div>
        <div className={h.pTitle}>{sample.id} {sample.title}</div>
        <div className={h.pMeta}>{chapterMinutes(sample)} min · notebook · quiz · slides</div>
        <div className={h.pBar}><span style={{width: last ? '62%' : '38%'}} /></div>
        <div className={h.pGrid}>
          <div><b>{done || 12}</b><span>chapters done</span></div>
          <div><b>{Object.keys(p.quiz).length || 9}</b><span>quizzes</span></div>
          <div><b>{done ? Math.round((100 * done) / ALL_CHAPTERS.length) : 7}%</b><span>overall</span></div>
        </div>
      </div>
    </div>
  );
}

function HeroCtas() {
  const p = useProgress();
  const returning = p.completed.length > 0 || !!p.last;
  const last = p.last ? CHAPTER_BY_ID.get(p.last.id) : null;
  return (
    <div className={h.ctas}>
      {returning && last ? <Link className={s.btn} to={last.url}>Continue learning</Link> : <Link className={s.btn} to="/dashboard">Start learning free</Link>}
      <Link className={s.btnGhost} to="/courses">Browse 19 courses</Link>
    </div>
  );
}

function TrackCards() {
  const history = useHistory();
  const dash = useBaseUrl('/dashboard');
  return (
    <div className={s.grid3}>
      {TRACKS.filter((t) => t.id !== 'everything').map((t) => {
        const ch = trackChapters(t);
        return (
          <div key={t.id} className={`${s.card} ${h.trackCard}`}>
            <h3 className={h.cardH}>{t.name}</h3>
            <p className={h.cardP}>{t.who}</p>
            <p className={s.muted} style={{margin: 0}}>Phases {t.phases.filter((x) => x > 0).join(', ')}</p>
            <p className={s.muted} style={{margin: 0}}>{ch.length} chapters · {hours(ch.reduce((n, c) => n + chapterMinutes(c), 0))}</p>
            <div style={{marginTop: 'auto', paddingTop: '0.4rem'}}>
              <button type="button" className={`${s.btnGhost} ${s.btnSmall}`}
                onClick={() => { setPlan({track: t.id, hoursPerWeek: 4, startedAt: new Date().toISOString()}); history.push(dash); }}>
                Choose this track
              </button>
            </div>
          </div>
        );
      })}
    </div>
  );
}

export default function Home(): React.JSX.Element {
  const stats = [
    [String(PHASES.length), 'phases'],
    [String(ALL_CHAPTERS.length), 'chapters'],
    [String(NOTEBOOKS), 'Colab notebooks'],
    [String(DECKS), 'slide decks'],
    [`${Math.round(TOTAL_MINUTES / 60)} h`, 'of learning'],
  ];
  return (
    <Layout
      title="Production AI for regulated industries"
      description="Free, open AI curriculum from machine learning foundations to production agentic AI, with interactive chapters, Colab notebooks, slide decks and quizzes grounded in finance, healthcare and telecom.">
      <header className={h.hero}>
        <div className={h.heroInner}>
          <div className={h.heroText}>
            <p className={s.kicker}>Free and open · Learn at your own pace</p>
            <h1 className={h.title}>Production AI for regulated industries</h1>
            <p className={h.sub}>
              Go from machine learning foundations to agentic AI you can ship, with interactive chapters, hands-on notebooks, slide decks and quizzes built around real finance, healthcare and telecom work.
            </p>
            <HeroCtas />
            <p className={h.note}>No account or installs. Your progress saves in your browser.</p>
          </div>
          <HeroPreview />
        </div>
      </header>

      <section className={h.stats} aria-label="Program at a glance">
        {stats.map(([v, l]) => <div key={l} className={h.stat}><b>{v}</b><span>{l}</span></div>)}
      </section>

      <main>
        <section className={h.band}>
          <div className={h.inner}>
            <p className={s.kicker}>How it works</p>
            <h2 className={h.h2}>Every chapter, the same four steps</h2>
            <div className={s.grid4}>
              {STEPS.map((x) => (
                <div key={x.n} className={s.card}>
                  <span className={h.stepN}>{x.n}</span>
                  <h3 className={h.cardH}>{x.t}</h3>
                  <p className={h.cardP}>{x.d}</p>
                </div>
              ))}
            </div>
          </div>
        </section>

        <section className={h.band}>
          <div className={h.inner}>
            <p className={s.kicker}>Learning tracks</p>
            <h2 className={h.h2}>Pick a path that fits where you are</h2>
            <TrackCards />
          </div>
        </section>

        <section className={h.band}>
          <div className={h.inner}>
            <p className={s.kicker}>Built for regulated industries</p>
            <h2 className={h.h2}>Real use cases, real rules</h2>
            <p className={h.lead}>Every chapter shows how the idea applies in finance, healthcare and telecom. Phase 16 goes deep on the regulations and the agents that matter most in each.</p>
            <div className={s.grid3}>
              {DOMAINS.map((d) => (
                <div key={d.t} className={s.card}>
                  <h3 className={h.cardH}>{d.t}</h3>
                  <ul className={h.list}>{d.items.map((i) => <li key={i}>{i}</li>)}</ul>
                  <Link to={d.to} className={h.more}>Explore {d.t.toLowerCase()} →</Link>
                </div>
              ))}
            </div>
          </div>
        </section>

        <section className={h.band}>
          <div className={h.inner}>
            <p className={s.kicker}>The curriculum</p>
            <h2 className={h.h2}>19 phases, from first principles to your capstone</h2>
            <div className={s.grid3}>
              {GROUPS.map((g) => (
                <div key={g.name} className={s.card}>
                  <h3 className={h.cardH}>{g.name}</h3>
                  <p className={h.cardP}>{g.d}</p>
                  <ul className={h.phaseLinks}>
                    {PHASES.filter((p) => p.num >= g.range[0] && p.num <= g.range[1]).map((p) => (
                      <li key={p.num}><Link to={p.url}><span>{p.num}</span>{p.title}</Link></li>
                    ))}
                  </ul>
                </div>
              ))}
            </div>
            <div style={{textAlign: 'center', marginTop: '1.5rem'}}><Link className={s.btnGhost} to="/courses">See all courses</Link></div>
          </div>
        </section>

        <section className={h.band}>
          <div className={`${h.inner} ${h.split}`}>
            <div>
              <p className={s.kicker}>Finish with proof</p>
              <h2 className={h.h2}>A capstone you can show</h2>
              <p className={h.lead}>Build one end-to-end agent with sandboxed tools, policies, traces and evals, then assess it with the published rubric. The certification map shows which exams each phase prepares you for.</p>
              <div className={h.ctas} style={{justifyContent: 'flex-start'}}>
                <Link className={s.btn} to="/docs/capstones-and-contributing/18-3-capstone-project-briefs">See capstone briefs</Link>
                <Link className={s.btnGhost} to="/docs/capstones-and-contributing/18-6-certification-and-external-learning-path-mapping">Certification map</Link>
              </div>
            </div>
            <ol className={h.timeline}>
              <li><b>Brief</b><span>Nine sections, scope out included</span></li>
              <li><b>Evals first</b><span>At least eight tasks before the model</span></li>
              <li><b>Build in stages</b><span>One change per stage, measured</span></li>
              <li><b>Gated demo</b><span>Eval report, system card, review</span></li>
            </ol>
          </div>
        </section>

        <section className={h.band} aria-labelledby="faq-h">
          <div className={h.inner} style={{maxWidth: 860}}>
            <p className={s.kicker}>Questions</p>
            <h2 className={h.h2} id="faq-h">Frequently asked</h2>
            <div className={h.faq}>
              {FAQ.map(([q, a]) => (
                <details key={q}>
                  <summary>{q}</summary>
                  <p>{a}</p>
                </details>
              ))}
            </div>
          </div>
        </section>

        <section className={h.final}>
          <h2 className={h.h2}>Start your first chapter today</h2>
          <p className={h.lead} style={{margin: '0 auto 1.4rem'}}>Pick a track, set a weekly pace, and learn at your own speed.</p>
          <HeroCtas />
        </section>
      </main>
    </Layout>
  );
}
