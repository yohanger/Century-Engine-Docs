// @author: ArielByx
// Fecha: 13/12/2026
// Descripcion del archivo: Configuración de documentación estática y localización de Century.
export default {
  title: 'Century Engine',
  tagline: 'Official documentation',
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
    colorMode: {defaultMode: 'dark', respectPrefersColorScheme: true},
    navbar: {title: 'Century Engine', logo: {alt: 'Century Engine', src: 'img/century.svg', srcDark: 'img/century-dark.svg'}, items: [
      {type: 'doc', docId: 'index', label: 'Manual', position: 'left'},
      {type: 'doc', docId: 'reference/index', label: 'Reference', position: 'left'},
      {type: 'docsVersionDropdown', position: 'right', dropdownActiveClassDisabled: true},
      {type: 'localeDropdown', position: 'right'},
      {href: '/Century-Engine-Docs/designer/', label: 'Designer', position: 'right'},
      {href: 'https://github.com/yohanger/Century-Engine-Docs', label: 'GitHub', position: 'right'},
    ]},
    footer: {style: 'dark', copyright: 'Century Engine · Documentation 1.0.0'},
  },
};
