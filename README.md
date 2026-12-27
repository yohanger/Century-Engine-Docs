# Century Engine Documentation — 1.0.0

**Preview source / Fuente de revisión. Not an approved official release / No es una edición oficial aprobada.**

The portal source is separate from the engine. The English Markdown is in `docs/`, the equivalent Spanish source in `i18n/es/docusaurus-plugin-content-docs/current/`. The reference data was refreshed on 27/12/2026 from engine revision `ad90fdd` (branch `1.0.0`). No engine checkout or private credentials are required to read the generated documentation.

`data/` contains source-derived metadata snapshots, not a copy of the engine source. `scripts/generate-reference.py` renders those snapshots to Markdown; it does not extract or validate the entire productive registry. Editorial chapters are kept outside its generated reference directories. Do not edit generated reference pages independently of the snapshots and generator.

## Local documentation commands

- `npm run generate`: regenerate the technical references and original tutorial projects with Python 3.
- `npm run verify`: verify navigation, language parity, declaration fingerprints, example archives and graph identities with Node.js and Python 3.
- `npm ci`: install the exact dependencies from the committed lockfile. Dependency security review is still pending.
- `npm run start`, `npm run build`, `npm run serve`: Docusaurus commands. The bilingual production build passed on revision `520fca7e166f97400cc119c1ff200418522c63b3`, before this refresh; browser and Designer authentication are still unverified.
- `npm run pdf`: render both languages with Pandoc and Python WeasyPrint from the same Markdown. The output is a review edition, not the final manual.

## Versioning and release

The configured current docs edition is 1.0.0. Use the Docusaurus versioning workflow only after a release has been approved, preserving both language versions. The workflow validates a clean build on pushes and pull requests. To deploy, open Actions → Documentation validation and publication → Run workflow, select `main` and `preview` (default) or `official`. Preview is publicly visible with a permanent bilingual review banner; it is not an approved release. Official deployment still requires all publication checks and bilingual editorial supplements. Both modes use the same Pages destination and replace the previous deployment. Do not enable publication flags to bypass validation.

The documentation license and redistribution permissions remain to be ratified. Do not infer a license from the existence of this repository source.


## Coverage of this local edition

531 pages in each language, 190 matched LF type declarations, 49 node entries, 86 Event entries, 31 Widget entries, 273 Blueprint reference pages (indexes included), 57 Shader Graph descriptors and 14 animation graph kinds. Two original .lfproj files accompany the narrative tutorial. Archive integrity, internal references, syntax and negative tests passed; engine import, play, save/load and export remain untested here. The publication record remains closed until all acceptance evidence exists.

## Visual authoring / Designer

The Designer is integrated at `/Century-Engine-Docs/designer/`. See [DESIGNER.md](DESIGNER.md) for its bilingual file catalog, visual editor, media workflow, authentication and review. `npm run start` and `npm run build` prepare the pinned CMS package and its generated configuration; Python requires `requirements-designer.txt`. Generated API references remain owned by their metadata generators; per-reference visual notes and illustrations are merged from `data/editorial-notes/` before build and PDF. The public release gate is unchanged.
