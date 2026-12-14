# @author: ArielByx
# Fecha: 13/12/2026
# Descripcion del archivo: Contraste estático de declaraciones documentadas con la huella de la fuente.
from pathlib import Path
import json,re,sys
from designer import canonical_text
ROOT=Path(__file__).resolve().parents[1]
ROOTS={'en':ROOT/'docs','es':ROOT/'i18n/es/docusaurus-plugin-content-docs/current'}
# FNV-1a 32-bit over normalized TypeScript tokens (not a security hash).
EXPECTED=json.loads((ROOT/'data/api-declaration-fingerprints.json').read_text())
BARE={'game':'Game','input':'InputApi','save':'SaveApi','timeline':'TimelineApi','navigation':'NavApi','variables':'VariablesApi','graphics':'GraphicsApi','profile':'ProfileApi','animation':'AnimationApi','camera':'CameraApi','camera-shake':'CameraShakeApi','audio':'AudioApi','ui':'UiApi','widget-instance':'WidgetInstance','physics':'PhysicsApi'}
def wrap(name,body):return 'interface '+name+' {\n'+body.strip()+'\n}'
def declarations(root):
    data={}
    for f in sorted((root/'reference/api').glob('*.md'))+sorted((root/'reference/nodes').glob('*.md')):
        if f.stem=='globals':continue
        for code in re.findall(r'```ts\n(.*?)\n```',canonical_text(f.read_text(encoding='utf-8'), 'en' if root==ROOTS['en'] else 'es'),re.S):
            if f.parent.name=='api' and f.stem=='node':
                base,_,script=code.partition('// NodeScriptHandle adds these declarations:')
                if not script:
                    base,_,script=code.partition('// NodeScriptHandle añade estas declaraciones:')
                if not script:
                    parts=re.split(r'^// .*NodeScriptHandle.*$',code,flags=re.M);base,script=parts
                code=wrap('NodeHandle extends Animatable',base)+'\n'+wrap('NodeScriptHandle extends NodeHandle',script)
            elif f.parent.name=='api' and f.stem in BARE:
                m=re.search(r'^(interface|type) \w+',code,re.M)
                if m:code=wrap(BARE[f.stem],code[:m.start()])+'\n'+code[m.start():]
                else:code=wrap(BARE[f.stem],code)
            for chunk in re.split(r'(?=^(?:interface|type) \w+)',code,flags=re.M):
                m=re.match(r'\s*(?:interface|type) (\w+)',chunk)
                if not m:continue
                name=m[1]
                if name in data:raise ValueError('duplicate declaration '+name)
                data[name]=(f,chunk)
    return data
def fingerprint(s):
    a=2166136261
    for c in re.sub(r'[\s;]','',s).replace('"',"'"):
        a=((a^ord(c))*16777619)&0xffffffff
    return f'{a:08x}'
def main():
    failed=False
    for lang,root in ROOTS.items():
        data=declarations(root);missing=sorted(set(EXPECTED)-set(data));extra=sorted(set(data)-set(EXPECTED));diff={n:fingerprint(data[n][1]) for n in EXPECTED.keys()&data.keys() if fingerprint(data[n][1])!=EXPECTED[n]}
        print(json.dumps({'locale':lang,'expected':len(EXPECTED),'documented':len(data),'matched':len(EXPECTED)-len(missing)-len(diff),'missing':missing,'extra':extra,'different':diff},ensure_ascii=False));failed|=bool(missing or extra or diff)
    return int(failed)
if __name__=='__main__':sys.exit(main())
