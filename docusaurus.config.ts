import {themes as prismThemes} from 'prism-react-renderer';
import type {Config} from '@docusaurus/types';
import type * as Preset from '@docusaurus/preset-classic';
import remarkMath from 'remark-math';
import rehypeKatex from 'rehype-katex';

const config: Config = {
  stylesheets: [{href: '/AI-Regenesis-Learn/katex/katex.min.css', type: 'text/css'}],
  title: 'Regenesis Learn',
  tagline: 'Production AI for regulated industries: finance, healthcare and telecom',
  favicon: 'img/favicon.ico',

  future: {
    v4: true,
  },

  markdown: {
    mermaid: true,
    hooks: {
      onBrokenMarkdownLinks: 'throw',
    },
  },
  themes: [
    '@docusaurus/theme-mermaid',
    [
      '@easyops-cn/docusaurus-search-local',
      {
        hashed: true,
        indexDocs: true,
        indexPages: false,
        indexBlog: false,
        docsRouteBasePath: '/docs',
        highlightSearchTermsOnTargetPage: true,
        searchResultLimits: 8,
        explicitSearchResultPath: true,
      },
    ],
  ],

  headTags: [
    {tagName: 'link', attributes: {rel: 'manifest', href: '/AI-Regenesis-Learn/manifest.webmanifest'}},
    {tagName: 'meta', attributes: {name: 'theme-color', content: '#161826'}},
    {tagName: 'link', attributes: {rel: 'apple-touch-icon', href: '/AI-Regenesis-Learn/img/icon-192.png'}},
    {tagName: 'meta', attributes: {name: 'apple-mobile-web-app-capable', content: 'yes'}},
    {tagName: 'meta', attributes: {name: 'apple-mobile-web-app-title', content: 'Regenesis Learn'}},
  ],

  url: 'https://agenticforze.github.io',
  baseUrl: '/AI-Regenesis-Learn/',

  organizationName: 'AgenticForze',
  projectName: 'AI-Regenesis-Learn',

  onBrokenLinks: 'throw',

  i18n: {
    defaultLocale: 'en',
    locales: ['en'],
  },

  presets: [
    [
      'classic',
      {
        docs: {
          path: 'docs',
          routeBasePath: 'docs',
          sidebarPath: './sidebars.ts',
          editUrl: 'https://github.com/AgenticForze/AI-Regenesis-Learn/tree/main/',
          showLastUpdateTime: true,
          remarkPlugins: [remarkMath],
          rehypePlugins: [rehypeKatex],
        },
        blog: false,
        theme: {
          customCss: './src/css/custom.css',
        },
      } satisfies Preset.Options,
    ],
  ],

  themeConfig: {
    image: 'img/social-card.jpg',
    colorMode: {
      defaultMode: 'dark',
      disableSwitch: true,
      respectPrefersColorScheme: false,
    },
    metadata: [
      {name: 'keywords', content: 'AI course, agentic AI, RAG, LLM, MLOps, AgentOps, AI governance, finance AI, healthcare AI, telecom AI'},
      {name: 'twitter:card', content: 'summary_large_image'},
    ],
    navbar: {
      title: 'Regenesis Learn',
      logo: {
        alt: 'Regenesis Learn',
        src: 'img/logo.svg',
      },
      items: [
        {to: '/courses', label: 'Courses', position: 'left'},
        {
          type: 'docSidebar',
          sidebarId: 'phaseSidebar',
          position: 'left',
          label: 'Curriculum',
        },
        {to: '/docs/orientation/0-2-learning-paths-personas', label: 'Learning paths', position: 'left'},
        {to: '/docs/capstones-and-contributing/18-3-capstone-project-briefs', label: 'Capstones', position: 'left'},
        {type: 'search', position: 'right'},
        {to: '/dashboard', label: 'My learning', position: 'right', className: 'navbar-cta'},
        {
          href: 'https://github.com/AgenticForze/AI-Regenesis-Learn',
          position: 'right',
          label: 'GitHub',
          className: 'header-github-link',
          'aria-label': 'GitHub repository',
        },
      ],
    },
    footer: {
      style: 'dark',
      links: [
        {
          title: 'Learn',
          items: [
            {label: 'Courses', to: '/courses'},
            {label: 'My learning', to: '/dashboard'},
            {label: 'Curriculum map', to: '/docs'},
            {label: 'Learning paths', to: '/docs/orientation/0-2-learning-paths-personas'},
            {label: 'AI roles map', to: '/docs/orientation/0-3-ai-roles-in-the-market'},
          ],
        },
        {
          title: 'Popular',
          items: [
            {label: 'RAG and knowledge systems', to: '/docs/rag-knowledge-systems'},
            {label: 'Agentic architectures', to: '/docs/agentic-architectures'},
            {label: 'Enterprise AgentOps and governance', to: '/docs/enterprise-agentops-governance'},
            {label: 'Domain deep dives', to: '/docs/domain-deep-dives'},
            {label: 'Capstone briefs', to: '/docs/capstones-and-contributing/18-3-capstone-project-briefs'},
          ],
        },
        {
          title: 'About',
          items: [
            {label: 'About Regenesis Learn', to: '/about'},
            {label: 'Roadmap', to: '/roadmap'},
            {label: 'Changelog', to: '/changelog'},
            {label: 'Privacy', to: '/privacy'},
            {label: 'Contribute', to: '/docs/capstones-and-contributing/18-7-contribution-guide'},
            {label: 'GitHub', href: 'https://github.com/AgenticForze/AI-Regenesis-Learn'},
          ],
        },
      ],
      copyright: `© ${new Date().getFullYear()} Regenesis Learn · Content licensed CC BY-SA 4.0 · Not legal, clinical or investment advice.`,
    },
    prism: {
      // The site's `--ifm-background-color` is forced dark for both
      // `data-theme` values (see the "Unified LMS visual system" block in
      // src/css/custom.css), so the code block theme must be too — oneLight
      // pairs dark syntax-highlighted text with the site's dark page
      // background and becomes unreadable.
      theme: prismThemes.oneDark,
      darkTheme: prismThemes.oneDark,
      additionalLanguages: ['python', 'bash', 'json', 'yaml'],
    },
    mermaid: {
      theme: {light: 'neutral', dark: 'dark'},
    },
    docs: {
      sidebar: {
        hideable: true,
        autoCollapseCategories: true,
      },
    },
  } satisfies Preset.ThemeConfig,
};

export default config;
