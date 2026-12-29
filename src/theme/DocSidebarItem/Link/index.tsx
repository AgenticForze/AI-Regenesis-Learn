import React from 'react';
import Link from '@theme-original/DocSidebarItem/Link';
import type LinkType from '@theme/DocSidebarItem/Link';
import type {WrapperProps} from '@docusaurus/types';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import {CHAPTER_BY_URL} from '@site/src/lib/catalog';
import {useProgress} from '@site/src/lib/progress';

type Props = WrapperProps<typeof LinkType>;

/** Adds a check mark to sidebar entries for chapters the learner has completed. */
export default function LinkWrapper(props: Props): React.JSX.Element {
  const s = useProgress();
  const {siteConfig} = useDocusaurusContext();
  const base = siteConfig.baseUrl.replace(/\/$/, '');
  const href = (props.item.href || '').replace(base, '').replace(/\/$/, '');
  const chapter = CHAPTER_BY_URL.get(href);
  const done = chapter ? s.completed.includes(chapter.id) : false;
  if (!done) return <Link {...props} />;
  return <Link {...props} item={{...props.item, className: `${props.item.className || ''} rgl-done`.trim()}} />;
}
