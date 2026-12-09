// @ts-check
// `@type` JSDoc annotations allow editor autocompletion and type checking
// (when paired with `@ts-check`).
// There are various equivalent ways to declare your Docusaurus config.
// See: https://docusaurus.io/docs/api/docusaurus-config

import { themes as prismThemes } from 'prism-react-renderer';
import remarkMath from 'remark-math';
import rehypeKatex from 'rehype-katex';

// MediaWiki 在自己的 MathJax 配置里扩展了一批宏（\C \R \N \Z \Q \F \sgn …），
// 维基原文大量使用，但 KaTeX 不认识，页面上会渲染成红色 parse error。
// 这里把它们补上，新导入的条目不用再手工替换。
// 参考 https://en.wikipedia.org/wiki/Help:Displaying_a_formula
// docs/wow/capycraft 是 submodule，9710 篇魔兽数据，占全站 99.8%。
// 全量塞进 webpack 会 OOM（4GB 堆 / 约 12 分钟就崩），所以默认 npm run build 走混合构建：
// 主站带 SKIP_WOW=1 编译，这 9710 篇由 scripts/render_wow.mjs 逐文件渲染成静态 HTML，
// 合并写进同一个 build/。只有显式 npm run build:full / build:big 才会把它们交给 Docusaurus。
const SKIP_WOW = process.env.SKIP_WOW === '1';
const DEFAULT_EXCLUDE = [
  '**/_*.{js,jsx,ts,tsx,md,mdx}',
  '**/_*/**',
  '**/*.test.{js,jsx,ts,tsx}',
  '**/__tests__/**',
];

const katexMacros = {
  '\\R': '\\mathbb{R}',
  '\\C': '\\mathbb{C}',
  '\\N': '\\mathbb{N}',
  '\\Z': '\\mathbb{Z}',
  '\\Q': '\\mathbb{Q}',
  '\\F': '\\mathbb{F}',
  '\\sgn': '\\operatorname{sgn}',
  '\\arccot': '\\operatorname{arccot}',
  '\\arcsec': '\\operatorname{arcsec}',
  '\\arccsc': '\\operatorname{arccsc}',
};

// This runs in Node.js - Don't use client-side code here (browser APIs, JSX...)

/** @type {import('@docusaurus/types').Config} */
const config = {
  title: '中国百科',
  tagline: 'Dinosaurs are cool',
  favicon: 'img/favicon.ico',
  future: {
    v4: false,
    // 换成 Rspack + SWC，内存和时间都会明显下降。@docusaurus/faster 已作为
    // devDependency 安装，`npm run build`（--skip-wow）会自动设 FASTER=1；
    // 也可手动 `npm run build:faster` 用于全量构建。
    //
    // 注意三点：
    // - 老名字是 `experimental_faster`，3.10 起已改名 `faster`，用老名字会直接报错。
    // - 别用 `faster: true` 这个快捷写法：它会把 `ssgWorkerThreads` 也打开，
    //   而该项要求 `v4.removeLegacyPostBuildHeadAttribute` 为 true，否则构建报错。
    //   所以这里显式列要开的项，把该项跳过去。
    // - `swcHtmlMinimizer` 必须关：它是唯一由 Docusaurus 在 SSG 阶段直接 require 的
    //   原生 npm 包（@swc/html）。Cloudflare 构建盘上加载会抛 ERR_SWC_NATIVE_CACHE，
    //   导致整个构建失败。关掉后 HTML 压缩回退到纯 JS 的 html-minifier-terser。
    //   JS/CSS 压缩不受影响——Rspack 下由 @rspack 内置的 SWC / LightningCSS 完成。
    ...(process.env.FASTER === '1'
      ? {
          faster: {
            swcJsLoader: true,
            swcJsMinimizer: true,
            swcHtmlMinimizer: false,
            lightningCssMinimizer: true,
            mdxCrossCompilerCache: true,
            rspackBundler: true,
            rspackPersistentCache: true,
          },
        }
      : {}),
  },
  trailingSlash: false,

  // /wiki/wow/** 是 render_wow.mjs 生成的静态页，不在 Docusaurus 路由表里。
  // 这个 client module 把指向它们的站内点击改成整页跳转，避免 React Router
  // 渲染 NotFound（见 src/clientModules/wowStaticNav.js）。
  clientModules: ['./src/clientModules/wowStaticNav.js'],

  // Set the production url of your site here
  url: 'https://zh.chinapedia.org',
  // Set the /<baseUrl>/ pathname under which your site is served
  // For GitHub pages deployment, it is often '/<projectName>/'
  baseUrl: '/',

  // GitHub pages deployment config.
  // If you aren't using GitHub pages, you don't need these.
  organizationName: 'liruqi', // Usually your GitHub org/user name.
  projectName: 'zh.chinapedia', // Usually your repo name.

  onBrokenLinks: 'log',

  // Even if you don't use internationalization, you can use this field to set
  // useful metadata like html lang. For example, if your site is Chinese, you
  // may want to replace "en" with "zh-Hans".
  i18n: {
    defaultLocale: 'zh-Hans',
    locales: ['zh-Hans'],
  },

  presets: [
    [
      'classic',
      /** @type {import('@docusaurus/preset-classic').Options} */
      ({
        docs: {
          sidebarPath: './sidebars.js',
          routeBasePath: 'wiki',
          exclude: SKIP_WOW ? ['wow/**', ...DEFAULT_EXCLUDE] : DEFAULT_EXCLUDE,
          remarkPlugins: [remarkMath],
          rehypePlugins: [[rehypeKatex, { macros: katexMacros }]],
          // Please change this to your repo.
          // Remove this to remove the "edit this page" links.
          editUrl: ({ docPath }) => {
            if (docPath.startsWith('wow/capycraft/')) {
              return `https://github.com/liruqi/capycraft/edit/main/${docPath.substring(
                'wow/capycraft/'.length,
              )}`;
            }
            return `https://github.com/liruqi/zh.chinapedia/edit/main/docs/${docPath}`;
          },
        },
        blog: {
          showReadingTime: true,
          feedOptions: {
            type: ['rss', 'atom'],
            xslt: true,
          },
          // Please change this to your repo.
          // Remove this to remove the "edit this page" links.
          editUrl: 'https://github.com/liruqi/zh.chinapedia/edit/main/blog/',
          // Useful options to enforce blogging best practices
          onInlineTags: 'warn',
          onInlineAuthors: 'warn',
          onUntruncatedBlogPosts: 'ignore',
          // 和 docs 一样接上数学管线。**不加这两行，博客里的 $…$ / $$…$$ 根本不是公式**：
          // remark-math 缺席时公式里的 {…} 会被 MDX 当成 JS 表达式交给 acorn，
          // 第一个 {\ 就报 `Could not parse expression with acorn`（整站构建失败）。
          // 实测：09-18 那篇报在 `{\lfloor x\rfloor}`（正文偏移 1054 + frontmatter 189 = 1243），
          // 09-23 那篇报在 `{\infty}`（偏移 443），与报错里的 place.offset 逐字节对上。
          remarkPlugins: [remarkMath],
          rehypePlugins: [[rehypeKatex, { macros: katexMacros }]],
        },
        theme: {
          customCss: './src/css/custom.css',
        },
      }),
    ],
  ],
  stylesheets: [
    {
      href: 'https://cdn.jsdelivr.net/npm/katex@0.16.47/dist/katex.min.css',
      type: 'text/css',
      integrity: 'sha384-nH0MfJ44wi1dd7w6jinlyBgljjS8EJAh2JBoRad8a3VDw2K69vfaaqm4WnR+gXtA',
      crossorigin: 'anonymous',
    },
  ],
  themeConfig:
    /** @type {import('@docusaurus/preset-classic').ThemeConfig} */
    ({
      // Replace with your project's social card (used for Open Graph)
      image: 'img/docusaurus-social-card.jpg',
      // Global meta tags (including Twitter Card)
      metadata: [
        { name: 'twitter:card', content: 'summary_large_image' },
        { name: 'twitter:site', content: '@zhchinapedia' },
        { name: 'twitter:creator', content: '@zhchinapedia' },
        { name: 'og:locale', content: 'zh_CN' },
        { name: 'og:type', content: 'website' },
        { name: 'og:site_name', content: '中国百科' },
      ],
      colorMode: {
        respectPrefersColorScheme: true,
      },
      navbar: {
        title: '中国百科',
        logo: {
          alt: 'My Site Logo',
          src: 'img/logo.svg',
        },
        items: [
          {
            type: 'docSidebar',
            sidebarId: 'tutorialSidebar',
            position: 'left',
            label: '条目',
          },
          // wow 分区走混合构建（docs/wow/** 被 exclude，页面由 scripts/render_wow.mjs
          // 生成），不在 Docusaurus 的路由表里。这里用 type: 'html' 直出原生 <a>：
          // 用 href 的话 Docusaurus 仍会渲染成 React Router 的 <Link>，点击走客户端
          // 路由 → 命中不了路由 → 直接显示 NotFound，URL 停在 /wiki/wow。
          {
            type: 'html',
            position: 'left',
            value: '<a class="navbar__item navbar__link" href="/wiki/wow/">魔兽世界</a>',
          },
          { to: '/blog', label: '博客', position: 'left' },
          {
            href: 'https://github.com/liruqi/zh.chinapedia',
            label: 'GitHub',
            position: 'right',
          },
        ],
      },
      footer: {
        style: 'dark',
        links: [
          {
            title: 'Docs',
            items: [
              {
                label: '条目',
                to: '/wiki/intro',
              },
              // 同上：必须是原生 <a>，否则 footer 的 Link 也会走客户端路由
              { html: '<a class="footer__link-item" href="/wiki/wow/">魔兽世界</a>' },
            ],
          },
          {
            title: 'Community',
            items: [
              {
                label: 'Stack Overflow',
                href: 'https://stackoverflow.com/questions/tagged/docusaurus',
              },
              {
                label: 'Discord',
                href: 'https://discordapp.com/invite/docusaurus',
              },
              {
                label: 'X',
                href: 'https://x.com/docusaurus',
              },
            ],
          },
          {
            title: 'More',
            items: [
              {
                label: 'Blog',
                to: '/blog',
              },
              {
                label: 'GitHub',
                href: 'https://github.com/liruqi/zh.chinapedia',
              },
            ],
          },
        ],
        copyright: `Copyright © ${new Date().getFullYear()} 中国百科. Built with Docusaurus.`,
      },
      prism: {
        theme: prismThemes.github,
        darkTheme: prismThemes.dracula,
      },
    }),
};

export default config;
