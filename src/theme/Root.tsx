import React, {useEffect} from 'react';
import '@fontsource-variable/inter';
import {useLocation} from '@docusaurus/router';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import {CHAPTER_BY_URL} from '@site/src/lib/catalog';
import {recordVisit} from '@site/src/lib/progress';

export default function Root({children}: {children: React.ReactNode}): React.ReactNode {
  const location = useLocation();
  const {siteConfig} = useDocusaurusContext();

  useEffect(() => {
    const embedded = new URLSearchParams(location.search).has('lms-embed');
    const html = document.documentElement;
    if (embedded) {
      html.dataset.lmsEmbed = 'true';
      html.dataset.theme = 'dark';
    } else {
      delete html.dataset.lmsEmbed;
    }
  }, [location.search]);

  // Remember the last chapter opened, so the dashboard can offer "Continue where you left off".
  useEffect(() => {
    const base = siteConfig.baseUrl.replace(/\/$/, '');
    const route = location.pathname.replace(base, '').replace(/\/$/, '');
    const chapter = CHAPTER_BY_URL.get(route);
    if (chapter) recordVisit({id: chapter.id, title: chapter.title, url: chapter.url});
  }, [location.pathname, siteConfig.baseUrl]);

  // Accessibility touch-ups for rendered Markdown: wide tables that scroll sideways on small
  // screens must be reachable by keyboard, and task-list checkboxes need an accessible name.
  useEffect(() => {
    const t = window.setTimeout(() => {
      document.querySelectorAll<HTMLElement>('.theme-doc-markdown table, .katex-display, [data-scroll-region]').forEach((el) => {
        if (el.scrollWidth > el.clientWidth + 1 && !el.hasAttribute('tabindex')) {
          el.setAttribute('tabindex', '0');
          if (!el.getAttribute('aria-label')) el.setAttribute('aria-label', el.tagName === 'TABLE' ? 'Table (scrolls sideways)' : 'Scrollable content');
        }
      });
      document.querySelectorAll<HTMLInputElement>('.task-list-item > input[type="checkbox"]').forEach((cb) => {
        if (!cb.getAttribute('aria-label')) cb.setAttribute('aria-label', (cb.parentElement?.textContent || 'Checklist item').trim().slice(0, 120));
      });
    }, 300);
    return () => window.clearTimeout(t);
  }, [location.pathname]);

  return children;
}
