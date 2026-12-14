# @author: ArielByx
# Fecha: 13/12/2026
# Descripcion del archivo: Generación del PDF desde las fuentes editoriales comunes.
from pathlib import Path
import argparse, html, json, re, subprocess
from urllib.parse import unquote
from designer import read_document, apply_notes
from weasyprint import HTML, CSS
ROOT=Path(__file__).resolve().parents[1]
ROOTS={'en':ROOT/'docs','es':ROOT/'i18n/es/docusaurus-plugin-content-docs/current'}
def metadata(p):
    meta,body=read_document(p)
    return meta['title'],meta['sidebar_position'],body
def ordered(folder):
    candidates=[]
    for p in folder.iterdir():
        if p.is_file() and p.suffix=='.md':candidates.append((metadata(p)[1],p.name,p))
        elif p.is_dir() and (p/'_category_.json').exists():candidates.append((json.loads((p/'_category_.json').read_text())['position'],p.name,p))
    for _,_,p in sorted(candidates):
        if p.is_dir():yield from ordered(p)
        else:yield p
def build(lang,dest):
    root=ROOTS[lang]; paths=list(ordered(root)); es=lang=='es'
    if set(paths)!=set(root.rglob('*.md')):raise ValueError('PDF navigation differs from Markdown inventory')
    anchors={p.resolve():'doc-'+str(p.relative_to(root).with_suffix('')).replace('/','--').replace('.','-') for p in paths}
    contents=[]; toc=[]; chapter=0
    for p in paths:
        title,_,body=metadata(p); rel=p.relative_to(root); ident=anchors[p.resolve()]
        def link(m):
            prefix,target,suffix=m.groups()
            if target.startswith('/img/'):target=(ROOT/'static'/unquote(target[1:])).as_uri()
            elif target.endswith('.md'):target='#'+anchors[(p.parent/unquote(target)).resolve()]
            return prefix+target+(suffix or '')
        body=re.sub(r'\[([^\]\n]+)\]\(/downloads/([^\s)]+)\)',lambda m: m.group(1)+' (`PORTAL/static/downloads/'+m.group(2)+'`)',body)
        body=re.sub(r'(\]\()([^\s)]+)([ \t]+(?:"[^"\n]*"|\'[^\'\n]*\'))?\)',lambda m:link(m)+')',body)
        # Chapters follow editorial navigation; articles flow inside each chapter.
        major=len(rel.parts)==1 or (len(rel.parts)==2 and p.name=='index.md')
        family=rel.parts[0]=='reference' and len(rel.parts)==3 and p.name=='index.md'
        if major:
            chapter+=1
            title=f'{chapter:02d}  {title}'
        level=1 if major else 2 if len(rel.parts)<3 or family else 3
        if major or family or len(rel.parts)==2:toc.append((ident,title,1 if major else 2))
        fence=False; shifted=[]
        for row in body.splitlines():
            if re.match(r'^\s*(```|~~~)',row): fence=not fence
            if not fence and re.match(r'^#{1,6} ',row):
                n=len(row)-len(row.lstrip('#'));row='#'*min(6,max(level+1,n+level-1))+row[n:]
            shifted.append(row)
        body='\n'.join(shifted)
        kind='major' if major else 'family' if family else 'feature' if rel.as_posix() in {'getting-started/editor.md','editor/events.md','editor/widgets.md','editor/blueprint.md','tutorials/narrative.md'} else 'entry'
        contents.append(f'<div id="{ident}" class="{kind}"></div>\n\n'+('#'*level)+' '+title+'\n\n'+body+'\n\n')
    rendered=subprocess.run(['pandoc','-f','gfm','-t','html5','--wrap=none'],input='\n'.join(contents),text=True,check=True,capture_output=True).stdout
    # A standalone diagram is a figure in print; its Markdown alt text is its caption.
    rendered=re.sub(r'<p>(<img\b[^>]*?alt="([^"]*)"[^>]*?/?>)</p>',lambda m:'<figure>'+m.group(1)+'<figcaption>'+m.group(2)+'</figcaption></figure>',rendered)
    toc_html=''.join(f'<li class="depth{d}"><a href="#{i}">{html.escape(t)}</a></li>' for i,t,d in toc)
    cover=f'''<section class="cover"><div class="cover-mast"><img src="{(ROOT/'static/img/century.svg').as_uri()}" alt="Century Engine"><span>CENTURY ENGINE</span></div><div class="cover-rule"></div><p class="series">{'Manual de desarrollo de videojuegos' if es else 'Game development manual'}</p><h1>{'Documentación' if es else 'Documentation'}</h1><p class="cover-sub">{'Guía de uso, arquitectura y referencia técnica' if es else 'User guide, architecture and technical reference'}</p><div class="edition"><b>1.0.0</b><span>{'Edición en español' if es else 'English edition'}</span></div><p class="cover-status">{'Edición interna de revisión · 13 de diciembre de 2026' if es else 'Internal review edition · 13 December 2026'}<br>{'No publicar: validación integral pendiente.' if es else 'Not for publication: full validation pending.'}</p></section>'''
    doc=f'<!doctype html><html lang="{lang}"><head><meta charset="UTF-8"><title>Century Engine 1.0.0</title></head><body>{cover}<section class="toc"><h1>{"Contenido" if es else "Contents"}</h1><ol>{toc_html}</ol></section><main>{rendered}</main></body></html>'
    css=(ROOT/'src/css/manual-print.css').read_text(encoding='utf-8')
    dest.mkdir(parents=True,exist_ok=True); output=dest/f'Century-Engine-1.0.0-REVIEW-{lang.upper()}.pdf'
    HTML(string=doc,base_url=ROOT.as_uri()).write_pdf(output,stylesheets=[CSS(string=css)])
    print(f'{lang}: {len(paths)} topics, {output}',flush=True)
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=ROOT/'manual-review');parser.add_argument('--lang',choices=['en','es','both'],default='both');args=parser.parse_args()
    apply_notes()
    for lang in ROOTS if args.lang=='both' else [args.lang]:build(lang,args.output.resolve())
