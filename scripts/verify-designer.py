# @author: ArielByx
# Fecha: 13/12/2026
# Descripcion del archivo: Validación estática de rutas, autoridad editorial y formato YAML.
from pathlib import Path
from tempfile import TemporaryDirectory
from shutil import copytree
import json
from designer import ROOT, LOCALES, NOTES_ROOT, NOTES_HEADINGS, make_config, read_document, canonical_text, apply_notes, reference_paths


def require(condition, message):
    if not condition: raise ValueError(message)


def main():
    config=make_config()
    require(config['backend']=={'name':'github','repo':'yohanger/Century-Engine-Docs','branch':'main','auth_methods':['token'],'open_authoring':False},'Incorrect authority')
    require(config['publish_mode']=='editorial_workflow','Drafts must be reviewed')
    require(config['media_folder']=='/static/img' and config['public_folder']=='/img','Incorrect image mapping')
    paths=[]
    for c in config['collections']:
        require(c.get('publish') is False,'Merging must go through GitHub review')
        for f in c['files']:
            p=ROOT/f['file']; paths.append(f['file'])
            if f['format']=='raw':
                require(f['file'].startswith(NOTES_ROOT+'/'),'Raw source outside supplement folder')
                lang,rel=f['file'][len(NOTES_ROOT)+1:].split('/',1)
                require(rel in reference_paths(ROOT/LOCALES[lang]),'Supplement without reference')
                require({x['name'] for x in f['fields']}=={'body'},'Invalid supplement fields')
            else:
                require(p.is_file() and '/reference/' not in '/'+f['file'],'Generated or missing source exposed')
                meta,_=read_document(p)
                require({x['name'] for x in f['fields']}==set(meta)|{'body'},'Front matter would be lost')
            field=next(x for x in f['fields'] if x['name']=='body')
            require(field['modes']==['rich_text','raw'] and field['captioned_images'] is False and field['linked_images'] is False,'Markdown compatibility')
    require(len(paths)==len(set(paths)),'Duplicate file identity')
    # Negative checks use a disposable documentation tree; never alter production.
    with TemporaryDirectory() as tmp:
        temp=Path(tmp)
        for folder in LOCALES.values(): copytree(ROOT/folder,temp/folder)
        doc=temp/'docs/getting-started/editor.md'
        meta,body=read_document(doc)
        doc.write_text('---\ntitle: An unquoted YAML title\nsidebar_position: 3\n---\n\n'+body,encoding='utf-8')
        require(read_document(doc)[0]['title']=='An unquoted YAML title','CMS YAML round-trip compatibility')
        require(len(make_config(temp)['collections'])==len(config['collections']),'Valid edit rejected')
        doc.write_text('---\ntitle: Edited\nsidebar_position: 3\nunknown_field: true\n---\n\n'+body,encoding='utf-8')
        try: make_config(temp)
        except ValueError as e: require('Unmapped front matter' in str(e),'Unexpected error')
        else: raise AssertionError('Unmapped field accepted')
        # Test insertion, idempotency, edit and deletion of an optional note.
        target=temp/'docs/reference/nodes/node3d.md'
        original=target.read_text(encoding='utf-8')
        note=temp/NOTES_ROOT/'en/reference/nodes/node3d.md'
        note.parent.mkdir(parents=True)
        note.write_text('![Editor figure](/img/editor-orientation-en.svg)\n\nExample.',encoding='utf-8')
        require(apply_notes(temp)==1,'Note not applied')
        materialized=target.read_text(encoding='utf-8')
        require(canonical_text(materialized,'en')==original and note.read_text().strip() in materialized,'Canonical data changed')
        require(apply_notes(temp)==0,'Not idempotent')
        note.write_text('Revised example.',encoding='utf-8')
        require(apply_notes(temp)==1 and 'Revised example.' in target.read_text() and 'Editor figure' not in target.read_text(),'Note not replaced')
        note.unlink()
        require(apply_notes(temp)==1 and target.read_text()==original,'Note not removed cleanly')
        bad=note.with_name('unknown.md');bad.write_text('Invalid.',encoding='utf-8')
        try: apply_notes(temp)
        except ValueError as e: require('Unknown reference supplement' in str(e),'Unexpected supplement error')
        else: raise AssertionError('Unknown note accepted')
        bad.unlink()
        doc.unlink()
        try: make_config(temp)
        except ValueError as e: require('same relative path' in str(e),'Unexpected error')
        else: raise AssertionError('Missing translation accepted')
    require('vendor/sveltia-cms.js' in (ROOT/'static/designer/index.html').read_text(),'Runtime entry missing')
    package=json.loads((ROOT/'package.json').read_text())
    require(package['devDependencies']['@sveltia/cms']=='5.7.5','Unpinned CMS runtime')
    require('designer' in package['scripts']['prestart'] and 'designer' in package['scripts']['prebuild'],'Build integration missing')
    print(f'PASS Designer static contract: {len(paths)} editable targets; YAML, note round-trip and negative authority checks. Browser/auth/save NOT VERIFIED.')

if __name__=='__main__': main()
