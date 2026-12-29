import React from 'react';
import Layout from '@theme/Layout';
import Link from '@docusaurus/Link';
import s from '@site/src/css/learn.module.css';

export default function Privacy(): React.JSX.Element {
  return (
    <Layout title="Privacy" description="How Regenesis Learn handles your data: no accounts, no tracking, progress stored only in your browser.">
      <main className={s.page} style={{maxWidth: 780}}>
        <p className={s.kicker}>Privacy</p>
        <h1 className={s.h1}>Your data stays with you</h1>
        <p className={s.lead}>Last updated 28 December 2026.</p>

        <div className="markdown" style={{marginTop: '2rem'}}>
          <h2>What we store</h2>
          <p>
            Regenesis Learn has no accounts and runs no analytics or advertising trackers. Your progress (completed chapters,
            quiz scores, last chapter opened and your learning plan) is saved in your browser’s local storage on your
            device. It is never sent to us. Clearing your browser data, or using <strong>Reset progress</strong> on{' '}
            <Link to="/dashboard">My learning</Link>, removes it.
          </p>
          <h2>Moving your progress</h2>
          <p>
            Because nothing is stored on a server, progress does not follow you between browsers or devices. Use{' '}
            <strong>Download backup</strong> and <strong>Restore from file</strong> on your dashboard to move it.
          </p>
          <h2>Services the site relies on</h2>
          <ul>
            <li><strong>GitHub Pages</strong> hosts the site. Like any web host, GitHub may log technical request data such as IP addresses; see the <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub privacy statement</a>.</li>
            <li><strong>Google Colab</strong> opens when you choose <em>Open in Colab</em> on a chapter. Colab is a Google service with its own terms; notebooks use synthetic data only.</li>
            <li><strong>Search</strong> runs entirely in your browser from a downloaded index; your search terms are not sent anywhere.</li>
            <li>Fonts, math rendering and diagrams are served from this site, not from third-party networks.</li>
          </ul>
          <h2>Content</h2>
          <p>
            Course content is licensed CC BY-SA 4.0. Regulatory, clinical and financial material is for learning only and is not
            legal, clinical or investment advice.
          </p>
          <h2>Contact</h2>
          <p>
            Questions or concerns? Open an issue on <a href="https://github.com/AgenticForze/AI-Regenesis-Learn/issues">GitHub</a>.
          </p>
        </div>
      </main>
    </Layout>
  );
}
