# @author: ArielByx
# Fecha: 13/12/2026
# Descripcion del archivo: Configuración derivada del editor visual de capítulos bilingües.
from pathlib import Path
import argparse
import re
import yaml

ROOT = Path(__file__).resolve().parents[1]
LOCALES = {'en': 'docs', 'es': 'i18n/es/docusaurus-plugin-content-docs/current'}
REPOSITORY = 'yohanger/Century-Engine-Docs'
SITE = 'https://yohanger.github.io/Century-Engine-Docs/'
NOTES_ROOT = "data/editorial-notes"
NOTES_HEADINGS = {"en": "## Editorial notes and examples", "es": "## Notas y ejemplos complementarios"}
REFERENCE_FAMILIES = {".": ("Reference overview", "Índice de referencia"), "nodes": ("Nodes", "Nodos"), "events": ("Event commands", "Comandos Events"), "widgets": ("Widget controls", "Controles Widget"), "blueprint": ("Blueprint operations", "Operaciones Blueprint"), "api": ("API and graphs", "API y grafos")}
SECTIONS = {
    '.': ('Introduction', 'Introducción'),
    'getting-started': ('Getting started', 'Primeros pasos'),
    'fundamentals': ('Fundamentals', 'Fundamentos'),
    'editor': ('Editor manual', 'Manual del editor'),
    'systems': ('Engine systems', 'Sistemas del motor'),
    'tutorials': ('Tutorials', 'Tutoriales'),
    'distribution': ('Distribution', 'Distribución'),
}

def read_document(path):
    # YAML written by a CMS is not necessarily quoted like JSON.
    match = re.fullmatch(r'---\r?\n(.*?)\r?\n---\r?\n(.*)', path.read_text(encoding='utf-8'), re.S)
    if not match:
        raise ValueError(f'Invalid front matter: {path}')
    meta = yaml.safe_load(match[1])
    if not isinstance(meta, dict) or not isinstance(meta.get('title'), str) or not meta['title'].strip():
        raise ValueError(f'Missing title: {path}')
    position = meta.get('sidebar_position')
    if type(position) is not int or position < 1:
        raise ValueError(f'Invalid sidebar_position: {path}')
    return meta, match[2].strip()


def editorial_paths(base):
    return {p.relative_to(base).as_posix() for p in base.rglob('*.md') if p.relative_to(base).parts[0] != 'reference'}


def reference_paths(base):
    return {p.relative_to(base).as_posix() for p in (base/'reference').rglob('*.md')}


def body_field(es, supplemental=False):
    return {'name':'body','label':('Notas y ejemplos' if es else 'Notes and examples') if supplemental else ('Contenido' if es else 'Content'),
            'widget':'markdown','modes':['rich_text','raw'], 'editor_components':['code-block','image','table','hr'],
            'captioned_images':False,'linked_images':False,'sanitize_preview':True,
            'required':not supplemental,
            'hint': 'Inserta imágenes con texto alternativo y un pie en un párrafo normal. Usa Markdown para sintaxis técnica.' if es else 'Insert images with alt text and use a normal paragraph for the caption. Use Markdown mode for technical syntax.'}


def canonical_text(text, lang):
    # The heading is a reserved, readable boundary. Avoid MDX-specific comments
    # so web and PDF use exactly the same Markdown.
    boundary='\n\n'+NOTES_HEADINGS[lang]+'\n'
    return text.split(boundary,1)[0].rstrip()+'\n' if boundary in text else text


def apply_notes(root=ROOT):
    # Validate all source notes before making any changes to generated pages.
    changes=[]
    for lang,folder in LOCALES.items():
        base=root/folder
        targets=reference_paths(base)
        notes=root/NOTES_ROOT/lang
        notes_paths={p.relative_to(notes).as_posix() for p in notes.rglob('*.md')}
        if notes_paths-targets:
            raise ValueError(f'Unknown reference supplement ({lang}): {sorted(notes_paths-targets)}')
        for rel in sorted(targets):
            target=base/rel
            existing=target.read_text(encoding='utf-8')
            original=canonical_text(existing,lang)
            note=notes/rel
            body=note.read_text(encoding='utf-8').strip() if note.is_file() else ''
            if any(h in body for h in NOTES_HEADINGS.values()):
                raise ValueError(f'Reserved supplement heading in {note}')
            replacement=original.rstrip()+'\n\n'+NOTES_HEADINGS[lang]+'\n\n'+body+'\n' if body else original
            if replacement!=existing: changes.append((target,replacement))
    for path,text in changes:
        path.write_text(text,encoding='utf-8')
    return len(changes)


def make_config(root=ROOT):
    paths = {locale: editorial_paths(root / folder) for locale, folder in LOCALES.items()}
    if paths['en'] != paths['es']:
        raise ValueError('The editorial catalog requires both locale files at the same relative path')
    collections = []
    for locale, folder in LOCALES.items():
        es = locale == 'es'
        entries = {}
        for rel in sorted(paths[locale]):
            meta, body = read_document(root / folder / rel)
            if not body:
                raise ValueError(f'Empty document: {rel}')
            # A fixed file collection is intentionally used: a title change must
            # not rename the Markdown file or break existing internal links.
            unknown = set(meta) - {'title', 'sidebar_position', 'slug'}
            if unknown:
                raise ValueError(f'Unmapped front matter in {rel}: {sorted(unknown)}')
            fields = [
                {'name':'title','label':'Título' if es else 'Title','widget':'string'},
                {'name':'sidebar_position','label':'Orden en el menú' if es else 'Sidebar position','widget':'number','value_type':'int','min':1},
                body_field(es),
            ]
            if 'slug' in meta:
                fields.insert(2, {'name':'slug','widget':'hidden','default':meta['slug']})
            section = rel.split('/')[0] if '/' in rel else '.'
            doc = {'name':rel[:-3].replace('/','--'), 'label':meta['title'], 'file':f'{folder}/{rel}',
                   'format':'yaml-frontmatter','fields':fields}
            entries.setdefault(section, []).append((meta['sidebar_position'],doc))
        for section, rows in sorted(entries.items(), key=lambda v:(list(SECTIONS).index(v[0]) if v[0] in SECTIONS else len(SECTIONS),v[0])):
            label = SECTIONS.get(section,(section,section))[int(es)]
            collections.append({'name':f'{locale}-{section if section != "." else "home"}',
                                'label':f'{locale.upper()} · {label}',
                                'description': 'Fuentes editoriales. Las referencias generadas se actualizan desde sus datos.' if es else 'Editorial sources. Generated references are updated from their metadata.',
                                'publish':False,
                                'files':[doc for _,doc in sorted(rows,key=lambda r:(r[0],r[1]['file']))]})
    # Each generated reference has an optional independent Markdown supplement.
    # Sveltia file collections can create a listed missing file on first save.
    # No empty placeholder files, copied declarations or independent manuals.
    references={locale:reference_paths(root/folder) for locale,folder in LOCALES.items()}
    if references['en'] != references['es']:
        raise ValueError('Reference paths must match between languages')
    for locale,folder in LOCALES.items():
        es=locale=='es'
        groups={}
        for rel in sorted(references[locale]):
            meta,_=read_document(root/folder/rel)
            parts=rel.split('/')
            family=parts[1] if len(parts)>2 else '.'
            groups.setdefault(family,[]).append({'name':rel[:-3].replace('/','--'),'label':meta['title'],
                'file':f'{NOTES_ROOT}/{locale}/{rel}','format':'raw','fields':[body_field(es,True)]})
        for family,files in sorted(groups.items()):
            label=REFERENCE_FAMILIES.get(family,(family,family))[int(es)]
            collections.append({'name':f'{locale}-notes-{family if family!="." else "index"}',
                                'label':f'{locale.upper()} · {"Notas" if es else "Notes"} / {label}',
                                'description': 'Añade imágenes, ejemplos o explicaciones. La definición técnica se conserva.' if es else 'Add images, examples or explanations. The technical declaration stays unchanged.',
                                'publish':False,'files':files})
    return {
        'backend': {'name':'github','repo':REPOSITORY,'branch':'main','auth_methods':['token'],'open_authoring':False},
        'publish_mode':'editorial_workflow',
        'site_url':SITE,
        'media_folder':'/static/img','public_folder':'/img',
        'media_libraries':{'default':{'config':{'slugify_filename':True}}},
        'app_title':'Century Documentation Designer',
        'collections':collections,
    }


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--check',action='store_true')
    parser.add_argument('--apply-only',action='store_true')
    args=parser.parse_args()
    if args.apply_only:
        print(f'Designer: {apply_notes()} reference pages updated from editorial supplements.')
        return
    config=make_config()
    path=ROOT/'static/designer/config.yml'
    serialized='# @author: ArielByx\n# Fecha: 13/12/2026\n# Descripcion del archivo: Configuración generada de colecciones del Designer.\n'+yaml.safe_dump(config, allow_unicode=True, sort_keys=False, width=120)
    if args.check:
        if not path.is_file() or yaml.safe_load(path.read_text(encoding='utf-8')) != config:
            raise SystemExit('Designer config does not match the current editorial catalog')
    else:
        path.parent.mkdir(parents=True,exist_ok=True)
        path.write_text(serialized,encoding='utf-8')
    print(f"Designer: {sum(len(c['files']) for c in config['collections'])} editable articles or independent reference supplements.")

if __name__=='__main__': main()
