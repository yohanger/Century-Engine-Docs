# @author: ArielByx
# Fecha: 13/12/2026
# Descripcion del archivo: Validación estática de formato y referencias de los proyectos didácticos.
from pathlib import Path
import base64, hashlib, io, json, math, subprocess, tempfile, wave, zipfile
ROOT=Path(__file__).resolve().parents[1]

def require(ok,reason):
    if not ok: raise ValueError(reason)
def index(records,label):
    by={r['id']:r for r in records}
    require(len(by)==len(records) and all(by),f'Duplicate or empty {label} identity')
    return by
def check_tree(nodes,parent):
    for id,o in nodes.items():
        seen={id};p=parent(o)
        while p is not None:
            require(p in nodes and p not in seen,f'Invalid parent or cycle: {id}/{p}')
            seen.add(p);p=parent(nodes[p])

def verify(entries):
    m=json.loads(entries['project.json']);require(m['format']=='levelforge-project' and m['version']==3 and m['runtimeFormat']==2,'Project format')
    resources={}
    for kind in ['scenes','assets','scripts','uis','gameManagers']:
        for r in m[kind]:
            suffix='.scene.json' if kind=='scenes' else ''
            path=r['folder']+'/'+r['name']+suffix
            require(r['id'] not in resources and path in entries,f'Missing/duplicate resource: {path}')
            resources[r['id']]=(kind,path)
    require(set(entries)=={'project.json'}|{v[1] for v in resources.values()},'Unexpected package entry')
    scene=index(m['scenes'],'scene')[m['activeSceneId']];s=json.loads(entries[resources[scene['id']][1]])
    by=index(s['objects'],'node');check_tree(by,lambda o:o['parentId']);require(scene['count']==len(by),'Scene count')
    types={l.split('\t')[0] for l in (ROOT/'data/nodes.tsv').read_text().splitlines()}
    for o in by.values():
        require(o['type'] in types,'Unknown node type')
        require(all(isinstance(v,(int,float)) and math.isfinite(v) for k in ['position','rotation','scale'] for v in o[k]),'Invalid transform')
        require(all(resources.get(i,('',))[0]=='scripts' for i in o['scriptIds']),'Missing attached script')
        if o['type']=='collisionshape3d':
            require(by[o['parentId']]['type'] in ['staticbody3d','rigidbody3d','characterbody3d','area3d'],'Invalid physical parent')
            sh=o['props']['shape'];require(sh['type'] in ['BoxShape3D','CapsuleShape3D'],'Shape type')
            if sh['type']=='BoxShape3D':require(len(sh['size'])==3 and min(sh['size'])>0,'Box size')
            else:require(sh['height']>=2*sh['radius']>0,'Capsule size')
        if o['type']=='mesh':
            mesh=o['props']['mesh'];require(len(mesh['v'])%3==0 and all(len(f)>=3 and all(isinstance(i,int) and 0<=i<len(mesh['v'])//3 for i in f) for f in mesh['f']),'Mesh indices')
        if o['type']=='widget':
            require(by[o['props']['cameraId']]['type']=='camera','Widget camera')
            require(all(resources.get(e['resourceId'],('',))[0]=='uis' for e in o['props']['entries']),'Widget resource')
    manager=json.loads(entries[resources[scene['worldSettings']['gameManagerId']][1]])
    require(manager['id']==scene['worldSettings']['gameManagerId'] and by[manager['camera']]['type']=='camera','GameManager camera')
    terrain=s['terrain'];n=(terrain['segments']+1)*(terrain['segmentsZ']+1)
    require(len(base64.b64decode(terrain['heights'],validate=True))==n*4 and len(base64.b64decode(terrain['splat'],validate=True))==n*terrain['splatStride'],'Terrain size')
    commands={l.split('\t')[0] for l in (ROOT/'data/events.tsv').read_text().splitlines()}
    switches={i for i,n in enumerate(m['database']['switches'],1) if isinstance(n,str) and n};items=index(m['database'].get('items',[]),'item');timelines=index(m['timelines'],'timeline');ids=set()
    for o in by.values():
        if o['type']!='event':continue
        pages=index(o['props']['pages'],'page')
        if any(p['trigger'] in ('auto','signal') and p['list'] for p in pages.values()):
            require(by.get(o['props'].get('participantId'),{}).get('type')=='characterbody3d','Event participant missing')
        for p in pages.values():
            require(not p['cond'].get('sw1') or p['cond']['sw1'] in switches,'Condition switch missing')
            require(not p['cond'].get('item') or p['cond']['item'] in items,'Condition item missing')
            for c in p['list']:
                require(c['id'] not in ids and c['code'] in commands,'Unknown/duplicate command');ids.add(c['id']);v=c['p']
                if c['code']=='switch':require(v['id'] in switches,'Switch missing')
                if c['code']=='items':require(v['item'] in items,'Item missing')
                if c['code']=='sound':require(resources.get(v['clip'],('',))[0]=='assets','Audio missing')
                if c['code']=='text':require(v['widget'],'Dialogue widget missing')
                if c['code']=='timeline':require(v['timeline'] in timelines,'Timeline missing')
    for tl in timelines.values():
        for tr in tl['tracks']:
            if tr['kind']=='camera':
                keys=index(tr['keys'],'camera key');end=0
                require(all(k['sceneId']==scene['id'] and by.get(k['node'],{}).get('type')=='camera' for k in keys.values()),'Shot camera missing')
                for c in tr['clips']:
                    require(keys[c['from']]['t']<keys[c['to']]['t'] and abs(c['start']-end)<1e-6,'Shot source or gap');end=c['start']+c['duration']
                require(abs(end-tl['duration'])<1e-6,'Shots do not cover the timeline')
                continue
            require(all(0<=k['t']<=tl['duration'] for k in tr['keys']),'Timeline key')
            if tr['kind']=='commands':
                require(all(c['code'] in commands for k in tr['keys'] for c in k['list']),'Unknown timeline command');continue
            require(tr['node'] in by and tr['sceneId']==scene['id'],'Timeline node or scene missing')
            if tr['kind']=='audio':require(by[tr['node']]['type']=='audio' and resources.get(by[tr['node']]['props']['clip'],('',))[0]=='assets','AudioSource missing')
            else:require(all(isinstance(k['v'],(int,float)) or len(k['v'])==3 for k in tr['keys']),'Timeline value')
    w=json.loads(entries[next(v[1] for v in resources.values() if v[0]=='uis')]);controls=index(w['widgets'],'control');require(w['root'] in controls,'Widget root missing');parents={}
    for ctl in controls.values():
        for e in ctl['children']:
            require(e['id'] in controls and e['id'] not in parents,'Invalid Widget child');parents[e['id']]=ctl['id']
    check_tree(controls,lambda o:parents.get(o['id']));require(set(parents)==set(controls)-{w['root']},'Disconnected controls')
    g=w['blueprint']['graphs'][0];ops=index(g['nodes'],'graph node');links=index(g['links'],'graph link')
    signatures={'event.signal':({}, {'then':'exec','data':'json'}),'convert.string':({'value':'json'},{'result':'string'}),'widget.reference':({}, {'value':'control:TextBlock'}),'widget.set:text:string':({'in':'exec','value':'string','target':'control:TextBlock'},{'then':'exec'})}
    for n in ops.values():
        require(n['op'] in signatures,'Unexpected example operation')
        if n['op']=='widget.reference':require(controls[n['config']['widgetId']]['type']=='TextBlock','Wrong control reference')
    received=set()
    for l in links.values():
        a,b=l['from'],l['to'];output=signatures[ops[a['node']]['op']][1];inputs=signatures[ops[b['node']]['op']][0]
        require(a['pin'] in output and b['pin'] in inputs and output[a['pin']]==inputs[b['pin']],'Blueprint wire type mismatch')
        key=(b['node'],b['pin']);require(key not in received,'Duplicate input link');received.add(key)
    require(received=={(i,p) for i,n in ops.items() for p in signatures[n['op']][0]},'Unconnected input')
    for path in [v[1] for v in resources.values() if v[0]=='assets']:
        with wave.open(io.BytesIO(entries[path])) as wav:require(wav.getnframes()>0 and wav.getsampwidth()==2,'Audio format')
    with tempfile.TemporaryDirectory() as tmp:
        for path in [v[1] for v in resources.values() if v[0]=='scripts']:
            p=Path(tmp)/Path(path).name;p.write_bytes(entries[path])
            subprocess.run(['node','--check',str(p)],check=True,capture_output=True)
    return {'nodes':len(by),'commands':len(ids),'resources':len(resources),'blueprint_nodes':len(ops),'blueprint_links':len(links)}

def code_lines(text): return [l.strip() for l in text.splitlines() if l.strip() and not l.strip().startswith('//')]
def verify_page(lang,entries):
    # El código que se copia de la página debe ser el del proyecto terminado.
    page=(ROOT/{'EN':'docs','ES':'i18n/es/docusaurus-plugin-content-docs/current'}[lang]/'tutorials/midnight.md').read_text('utf-8')
    for name in ['House','Intruder']:
        block=page.split(f'```js title="{name}.js"\n')[1].split('```')[0]
        require(code_lines(block)==code_lines(entries[f'Assets/Scripts/{name}.js'].decode()),'Page code differs: '+name)
    # También los textos y mensajes que el lector escribe en los comandos.
    def commands(o):
        for v in (o.values() if isinstance(o,dict) else o if isinstance(o,list) else ()):yield from commands(v)
        if isinstance(o,dict) and 'code' in o and isinstance(o.get('p'),dict):yield o
    texts=[c['p'].get('text') or c['p'].get('code') for n in ('project.json','Assets/Scenes/House.scene.json') for c in commands(json.loads(entries[n])) if c['code'] in ('text','caption','script')]
    require(len(texts)>=10,'Page texts not found')
    for text in texts:require(text.replace('"',"'") in page,'Page text differs: '+text)

def main():
    for project in ['First-Narrative','Alone-Until-Midnight-Start','Alone-Until-Midnight']:
      for lang in ['EN','ES']:
        p=ROOT/'static/downloads'/f'{project}-1.0.0-{lang}.lfproj'
        with zipfile.ZipFile(p) as z:
            require(z.testzip() is None and len(set(z.namelist()))==len(z.namelist()),'Zip CRC or duplicate entry');entries={n:z.read(n) for n in z.namelist()}
        result=verify(entries)
        # Las pruebas negativas comprueban que un recurso perdido, un cable incorrecto y una cámara ausente son rechazados.
        for mutation in ['resource','wire']+(['camera'] if project=='Alone-Until-Midnight' else []):
            bad=dict(entries)
            if mutation=='resource':del bad[next(n for n in bad if n.startswith('Assets/Audio/'))]
            elif mutation=='camera':
                data=json.loads(bad['project.json']);data['timelines'][0]['tracks'][0]['keys'][0]['node']='missing';bad['project.json']=json.dumps(data).encode()
            else:
                path=next(n for n in bad if n.endswith('.widget'));widget=json.loads(bad[path]);widget['blueprint']['graphs'][0]['links'][0]['to']['pin']='value';bad[path]=json.dumps(widget).encode()
            try:verify(bad)
            except (ValueError,KeyError):pass
            else:raise AssertionError('Negative case accepted: '+mutation)
        if project=='Alone-Until-Midnight':verify_page(lang,entries)
        print(json.dumps({'file':p.name,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'status':'PASS','scope':'Static archive, cross-references, syntax and negative tests; no engine execution',**result},ensure_ascii=False))
if __name__=='__main__':main()
