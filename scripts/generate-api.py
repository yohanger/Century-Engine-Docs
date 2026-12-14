# @author: ArielByx
# Fecha: 13/12/2026
# Descripcion del archivo: Publicación de declaraciones de scripting desde metadatos únicos.
from pathlib import Path
import json,re
from designer import canonical_text
ROOT=Path(__file__).resolve().parents[1]
ROOTS={'en':ROOT/'docs','es':ROOT/'i18n/es/docusaurus-plugin-content-docs/current'}
handles=json.loads((ROOT/'data/node-script-handles.json').read_text())
extra=json.loads((ROOT/'data/api-supporting-types.json').read_text())
MARK='<!-- API-TYPES-GENERATED -->'
def page(p,title,pos,body):
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text('---\ntitle: '+json.dumps(title,ensure_ascii=False)+'\nsidebar_position: '+str(pos)+'\n---\n\n'+body.strip()+'\n',encoding='utf-8')
def append(p,body):
    heading=body.strip().splitlines()[0]
    original=canonical_text(p.read_text(encoding='utf-8'),'es' if ROOTS['es'] in p.parents else 'en').split(MARK,1)[0].split('\n'+heading+'\n',1)[0].rstrip()
    p.write_text(original+'\n\n'+body.strip()+'\n',encoding='utf-8')
def generate():
    for lang,root in ROOTS.items():
        es=lang=='es'; api=root/'reference/api'; nodes=root/'reference/nodes'
        notice=('Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.' if es else 'Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.')
        links=[]
        for i,(slug,(en,spa,code,intro_en,intro_es)) in enumerate(extra.items(),30):
            title=spa if es else en
            page(api/(slug+'.md'),title,i,(intro_es if es else intro_en)+'\n\n'+notice+'\n\n```ts\n'+code.strip()+'\n```')
            links.append(f'- [{title}]({slug}.md)')
        # Keep node-specific interfaces on the existing individual node reference pages.
        for ident,h in handles.items():
            path=nodes/(ident+'.md')
            assert path.exists(),ident
            code='interface '+h['name']+' extends '+h['bases']+' {\n  readonly type: '+repr(ident)+'\n'+''.join('  '+m+'\n' for m in h['members'])+'}\n'
            code+='interface '+h['script']+' extends NodeScriptHandle, '+h['name']+' {\n  readonly type: '+repr(ident)+'\n'+''.join('  '+m+'\n' for m in h['extra_script_members'])+'}'
            refs=['[NodeHandle](../api/node.md)']
            if 'MeshControls' in h['bases'] or ident=='light':refs.append('[MeshControls / LightHandle](../api/materials-and-light.md)')
            if ident in ('animationtree','event'):refs.append('[AnimationTreeControls](../api/animation-tree-types.md)')
            if ident=='camera':refs.append('[CameraApi](../api/camera.md)')
            append(path,('## Scripting: tipos declarados' if es else '## Scripting: declared types')+'\n\n'+notice+'\n\n```ts\n'+code+'\n```\n\n'+', '.join(refs)+'.')
        append(nodes/'widget.md',('## Scripting\n\nNo hay un WidgetNodeHandle especializado en la declaración inspeccionada. La API declarada utiliza instancias obtenidas mediante `game.ui.widgetEntry(nodeId, entryId)`; consulta [UiApi](../api/ui.md) y [WidgetInstance](../api/widget-instance.md).' if es else '## Scripting\n\nThe inspected declaration has no dedicated WidgetNodeHandle. The declared API uses instances obtained through `game.ui.widgetEntry(nodeId, entryId)`; see [UiApi](../api/ui.md) and [WidgetInstance](../api/widget-instance.md).'))
        append(api/'index.md',('## Tipos auxiliares' if es else '## Supporting types')+'\n\n'+'\n'.join(links)+'\n\n'+('[Tipos específicos de cada nodo](../nodes/index.md)' if es else '[Node-specific types](../nodes/index.md)')+'\n\n- [Shader Graph](shader-graph.md)\n- ['+('Grafos de animación' if es else 'Animation graphs')+'](animation-graph.md)')
        print(lang,len(extra),'supporting pages;',len(handles),'specialized node types')
if __name__=='__main__':generate()
