import React from 'react';
import Layout from '@theme/Layout';
import Link from '@docusaurus/Link';
import PageHeader from '@site/src/components/PageHeader';
import PrincipleCard from '@site/src/components/PrincipleCard';
import styles from './about.module.css';

const PRINCIPLES = [
  {
    number: '01',
    name: 'Dual-Altitude Explanation',
    description:
      "Every chapter opens with a one-minute summary and a plain-words explanation anyone can follow, then offers a runnable notebook and a folded Go deeper section with the full mechanics for readers who need to build or defend the concept technically.",
  },
  {
    number: '02',
    name: 'Comparative Framing',
    description:
      "Concepts are rarely taught in isolation. Each chapter includes a comparison table placing its subject next to the things people confuse it with (RAG vs. fine-tuning, agent vs. workflow, LangGraph vs. CrewAI), plus the most common mistakes and their fixes.",
  },
  {
    number: '03',
    name: 'Domain-Grounded, Not Toy-Grounded',
    description:
      'Every chapter carries worked use cases from finance and healthcare (and telecom in the domain phases), each with the problem, the fix and the risk to watch, plus a worked example with real numbers from its notebook, so learners see the concept solving a problem that looks like their job.',
  },
  {
    number: '04',
    name: 'Architecture-First for Anything Systems-Level',
    description:
      'Every chapter has an interactive, step-through diagram of how the concept flows, and every phase has one teaching deck with an overview and the top production anti-patterns for each module.',
  },
];

export default function About(): React.JSX.Element {
  return (
    <Layout
      title="About"
      description="Why Regenesis Learn is built the way it is — design philosophy, content standard, and how the site stays honest as it grows."
    >
      <div className={styles.container}>
        <PageHeader
          eyebrow="Design Philosophy"
          title="Why this site is built the way it is"
          subtitle="Regenesis Learn is a free, open curriculum that takes engineers and leaders from AI foundations to production agentic systems in regulated industries. Four principles run through all nineteen phases."
        />

        <div className={styles.grid}>
          {PRINCIPLES.map((p) => (
            <PrincipleCard key={p.number} {...p} />
          ))}
        </div>

        <section className={styles.section}>
          <h2>The chapter contract</h2>
          <p>
            Every live chapter follows the same learner-first template: objectives and time,
            In one minute, Why it matters, The idea in plain words, an interactive step-through
            diagram, a worked example, a Colab notebook, common mistakes, industry use cases, a
            comparison table, a scored quiz, key takeaways and a folded Go deeper section with the
            full technical depth. Each phase also has one teaching deck that opens at the right
            module from every chapter. See{' '}
            <Link to="/docs/orientation/0-6-content-standard-explained">
              0.6 The Content Standard, Explained
            </Link>{' '}
            for how to use each part.
          </p>
        </section>

        <section className={styles.section}>
          <h2>How the site stays honest as it grows</h2>
          <p>
            New chapters start from a GitHub issue, are written against the shared template, pass
            a linter and a build, and go live the moment they merge. Chapters that depend on facts
            that change (regulations, platforms, certifications) carry dates and sources and are
            reviewed quarterly. See the{' '}
            <Link to="/changelog">Changelog</Link> for what each pass found and fixed, and the{' '}
            <Link to="/roadmap">Roadmap</Link> for what ships next.
          </p>
        </section>

        <section className={styles.section}>
          <h2>Built with</h2>
          <p>
            Docusaurus 3 (React and MDX) with interactive components for diagrams, quizzes and
            progress; Jupyter notebooks that open in Google Colab; one generated slide deck per
            phase; and GitHub Actions to build and deploy on every merge to <code>main</code>. Learner
            progress is stored only in your browser (see the <Link to="/privacy">privacy note</Link>). See{' '}
            <a href="https://github.com/AgenticForze/AI-Regenesis-Learn">the GitHub repo</a> for the
            full stack and contribution workflow.
          </p>
        </section>
      </div>
    </Layout>
  );
}
