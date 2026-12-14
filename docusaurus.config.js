// @author: ArielByx
// Fecha: 13/12/2026
// Descripcion del archivo: Configuración de documentación estática y localización de Century.
const edition = process.env.CENTURY_DOCS_EDITION ?? 'preview';
if (!['preview', 'official'].includes(edition)) throw new Error(`Unknown documentation edition: ${edition}`);
const preview = edition === 'preview';

export default {
  title: 'Century Engine',
  tagline: preview ? 'Documentation preview' : 'Official documentation',
  favicon: 'img/century.svg',
  url: 'https://yohanger.github.io',
  baseUrl: '/Century-Engine-Docs/',
  organizationName: 'yohanger',
  projectName: 'Century-Engine-Docs',
  trailingSlash: true,
  onBrokenLinks: 'throw',
  markdown: {hooks: {onBrokenMarkdownLinks: 'throw'}},
  i18n: {defaultLocale: 'en', locales: ['en', 'es'], localeConfigs: {en: {label: 'English'}, es: {label: 'Español'}}},
  presets: [['classic', {
    docs: {sidebarPath: './sidebars.js', routeBasePath: '/', versions: {current: {label: '1.0.0', path: ''}}},
    blog: false,
    theme: {customCss: './src/css/custom.css'},
  }]],
  themes: [['@easyops-cn/docusaurus-search-local', {hashed: true, language: ['en', 'es'], indexBlog: false, docsRouteBasePath: '/'}]],
  themeConfig: {
    ...(preview ? {announcementBar: {
      id: 'century-docs-preview-1-0-0',
      content: 'PREVIEW 1.0.0 — Documentation under review / Documentación en revisión. Not an approved release / No es una edición aprobada.',
      backgroundColor: '#fff1c2', textColor: '#27221a', isCloseable: false,
    }} : {}),
    colorMode: {defaultMode: 'dark', respectPrefersColorScheme: true},
    navbar: {title: 'Century Engine', logo: {alt: 'Century Engine', src: 'img/century.svg', srcDark: 'img/century-dark.svg'}, items: [
      {type: 'doc', docId: 'index', label: 'Manual', position: 'left'},
      {type: 'doc', docId: 'reference/index', label: 'Reference', position: 'left'},
      {type: 'docsVersionDropdown', position: 'right', dropdownActiveClassDisabled: true},
      {type: 'localeDropdown', position: 'right'},
      {href: 'pathname:///designer/', label: 'Designer', position: 'right'},
      {href: 'https://github.com/yohanger/Century-Engine-Docs', label: 'GitHub', position: 'right'},
    ]},
    footer: {style: 'dark', copyright: preview ? 'Century Engine · Documentation 1.0.0 · Preview' : 'Century Engine · Documentation 1.0.0'},
  },
};
