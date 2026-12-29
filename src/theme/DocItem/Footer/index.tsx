import React from 'react';
import Footer from '@theme-original/DocItem/Footer';
import type FooterType from '@theme/DocItem/Footer';
import type {WrapperProps} from '@docusaurus/types';
import {useDoc} from '@docusaurus/plugin-content-docs/client';
import BrowserOnly from '@docusaurus/BrowserOnly';
import ChapterProgress from '@site/src/components/ChapterProgress';

type Props = WrapperProps<typeof FooterType>;

export default function FooterWrapper(props: Props): React.JSX.Element {
  const {frontMatter} = useDoc();
  const chapter = (frontMatter as {chapter?: string | number}).chapter;
  return (
    <>
      {chapter ? <BrowserOnly>{() => <ChapterProgress chapterId={String(chapter)} />}</BrowserOnly> : null}
      <Footer {...props} />
    </>
  );
}
