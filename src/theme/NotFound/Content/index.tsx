import React from 'react';
import Link from '@docusaurus/Link';
import s from '@site/src/css/learn.module.css';

export default function NotFoundContent(): React.JSX.Element {
  return (
    <main className={s.page} style={{maxWidth: 720, textAlign: 'center', paddingTop: '5rem'}}>
      <p className={s.kicker}>404 · Page not found</p>
      <h1 className={s.h1}>We couldn’t find that page</h1>
      <p className={s.lead} style={{margin: '0 auto 1.8rem'}}>
        It may have moved when chapters were renumbered. Try the search box at the top, or pick up from one of these.
      </p>
      <div className={s.row} style={{justifyContent: 'center'}}>
        <Link className={s.btn} to="/courses">Browse courses</Link>
        <Link className={s.btnGhost} to="/dashboard">My learning</Link>
        <Link className={s.btnGhost} to="/docs">Curriculum map</Link>
      </div>
    </main>
  );
}
