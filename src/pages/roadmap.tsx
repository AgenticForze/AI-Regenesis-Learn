import React from 'react';
import Layout from '@theme/Layout';
import Link from '@docusaurus/Link';
import PageHeader from '@site/src/components/PageHeader';
import styles from './roadmap.module.css';

type Status = 'shipped' | 'in-progress' | 'planned';

interface Milestone {
  id: string;
  scope: string;
  deliverable: string;
  status: Status;
}

const MILESTONES: Milestone[] = [
  {id: 'M0', scope: 'Site and Phase 0', deliverable: 'Site, design system, CI/CD, orientation chapters and the AI roles map.', status: 'shipped'},
  {id: 'M1', scope: 'Phases 1–4', deliverable: 'AI, machine learning, deep learning, NLP and generative AI foundations, with notebooks and decks.', status: 'shipped'},
  {id: 'M2', scope: 'Phases 5–7', deliverable: 'Prompt engineering and LLM apps, RAG (with the interactive course), fine-tuning and alignment.', status: 'shipped'},
  {id: 'M3', scope: 'Phases 8–12', deliverable: 'Agent foundations, frameworks landscape, agentic architectures, multi-agent systems, and the frameworks and protocols deep dive (MCP, A2A).', status: 'shipped'},
  {id: 'M4', scope: 'Phases 13–15', deliverable: 'Build your own LLM and SLM, hyperscaler platforms, enterprise AgentOps, security and governance.', status: 'shipped'},
  {id: 'M5', scope: 'Phases 16–18', deliverable: 'Finance, healthcare and telecom deep dives; frontier topics; production readiness, evals, capstones and the contribution guide.', status: 'shipped'},
  {id: 'M6', scope: 'Learner app', deliverable: 'Course catalog, My learning dashboard, completion tracking, quiz scores, search and backup of progress.', status: 'shipped'},
  {id: 'M7', scope: 'Q1 2027 review', deliverable: 'Quarterly review of fast-changing chapters: regulations (16.x), platforms (Phase 14), standards (17.9) and certifications (18.6).', status: 'in-progress'},
  {id: 'M8', scope: 'More practice', deliverable: 'More build-along tutorials, one per capstone brief, and more red-team eval tasks.', status: 'planned'},
  {id: 'M9', scope: 'Community', deliverable: 'Contributed use cases and chapters through the 18.7 contribution path.', status: 'planned'},
];

const STATUS_LABEL: Record<Status, string> = {
  shipped: 'Shipped',
  'in-progress': 'In progress',
  planned: 'Planned',
};

export default function Roadmap(): React.JSX.Element {
  return (
    <Layout
      title="Roadmap"
      description="What has shipped in Regenesis Learn and what comes next."
    >
      <div className={styles.container}>
        <PageHeader
          eyebrow="Build Roadmap"
          title="All 19 phases are live"
          subtitle="Every phase is written, with notebooks, decks and quizzes. Next comes quarterly review of fast-changing content and more hands-on practice."
        />

        <ol className={styles.timeline}>
          {MILESTONES.map((m) => (
            <li key={m.id} className={styles.item}>
              <div className={styles.marker}>
                <span className={`${styles.dot} ${styles[m.status]}`} />
                {m.id !== MILESTONES[MILESTONES.length - 1].id && <span className={styles.line} />}
              </div>
              <div className={styles.content}>
                <div className={styles.rowHead}>
                  <span className={styles.id}>{m.id}</span>
                  <span className={styles.scope}>{m.scope}</span>
                  <span className={`${styles.badge} ${styles[`badge-${m.status}`]}`}>
                    {STATUS_LABEL[m.status]}
                  </span>
                </div>
                <p className={styles.deliverable}>{m.deliverable}</p>
              </div>
            </li>
          ))}
        </ol>

        <p className={styles.note}>
          Want to help? See the <Link to="/docs/capstones-and-contributing/18-7-contribution-guide">contribution guide</Link>,
          and <Link to="/changelog">the changelog</Link> for what changed in each release.
        </p>
      </div>
    </Layout>
  );
}
