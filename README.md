# Century Engine Documentation — 1.0.0

**Internal review source / Fuente de revisión interna. Do not publish.**

The portal source is separate from the engine. The English Markdown is in `docs/`, the equivalent Spanish source in `i18n/es/docusaurus-plugin-content-docs/current/`. The source is tied to the engine revision approved for version 1.0.0. No engine checkout or private credentials are required to read the generated documentation.

`data/` contains source-derived metadata snapshots, not a copy of the engine source. `scripts/generate-reference.py` renders those snapshots to Markdown; it does not extract or validate the entire productive registry. Editorial chapters are kept outside its generated reference directories. Do not edit generated reference pages independently of the snapshots and generator.

## Local documentation commands

- `npm run generate`: regenerate the technical references and original tutorial projects with Python 3.
- `npm run verify`: verify navigation, language parity, declaration fingerprints, example archives and graph identities with Node.js and Python 3.
- `npm ci`: install the exact dependencies once the lockfile has been generated and audited. The current lockfile is missing because the npm registry could not be resolved in the preparation environment.
- `npm run start`, `npm run build`, `npm run serve`: Docusaurus commands; actual portal build and browser validation are still unverified.
- `npm run pdf`: render both languages with Pandoc and Python WeasyPrint from the same Markdown. The output is a review edition, not the final manual.

## Versioning and release

The configured current docs edition is 1.0.0. Use the Docusaurus versioning workflow only after a release has been approved, preserving both language versions. The workflow validates a clean build; the deployment job is manual and also checks the publication record. Do not enable publication flags to bypass validation. The documentation repository and Pages destination have not been created or configured by this work.

The documentation license and redistribution permissions remain to be ratified. Do not infer a license from the existence of this repository source.


## Coverage of this local edition

433 topics in each language, 158 matched LF type declarations, 43 node entries, 85 Event entries, 31 Widget entries, 193 Blueprint reference pages, 57 Shader Graph descriptors and 14 animation graph kinds. Two original .lfproj files accompany the narrative tutorial. Archive integrity, internal references, syntax and negative tests passed; engine import, play, save/load and export remain untested here. The publication record remains closed until all acceptance evidence exists.

## Visual authoring / Designer

The Designer is integrated at `/Century-Engine-Docs/designer/`. See [DESIGNER.md](DESIGNER.md) for its bilingual file catalog, visual editor, media workflow, authentication and review. `npm run start` and `npm run build` prepare the pinned CMS package and its generated configuration; Python requires `requirements-designer.txt`. Generated API references remain owned by their metadata generators; per-reference visual notes and illustrations are merged from `data/editorial-notes/` before build and PDF. The public release gate is unchanged.
