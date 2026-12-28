# @author: ArielByx
# Fecha: 13/12/2026
# Descripcion del archivo: Generación determinista de referencias bilingües desde metadatos documentales.
"""Generate the review snapshot. The data in data/ were transcribed from the
pinned engine revision; this does NOT certify completeness or run engine code.
Editorial prose lives outside reference/{nodes,events,widgets,blueprint}.
"""
from pathlib import Path
import csv
import json
import re
from collections import defaultdict

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data'
ROOTS = {'en': ROOT / 'docs', 'es': ROOT / 'i18n/es/docusaurus-plugin-content-docs/current'}

def rows(name, fields):
    with (DATA / name).open(encoding='utf-8', newline='') as f:
        result = list(csv.reader(f, delimiter='\t'))
    if any(len(row) != fields for row in result):
        raise ValueError(f'Invalid columns in {name}')
    return result

def text(en, es, lang):
    return en if lang == 'en' else es

def quoted(value):
    return '`' + str(value).replace('`', '\\`').replace('|','\\|').replace('\n',' ') + '`'

def plain(value):
    return str(value).replace('&','&amp;').replace('|','&#124;').replace('<','&lt;').replace('>','&gt;').replace('{','&#123;').replace('}','&#125;')

def json_literal(value):
    return json.dumps(value, ensure_ascii=False, separators=(',', ':'))

def safe_id(value):
    # Prefix all operation paths with their family. Never use display labels as identity.
    if not re.fullmatch(r'[A-Za-z0-9_.:-]+', value):
        raise ValueError(f'Invalid reference identity: {value}')
    return value.replace(':','--').replace('.','-')

def page(lang, rel, title, body, pos=1):
    path = ROOTS[lang] / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    raw = '---\ntitle: ' + json.dumps(title, ensure_ascii=False) + '\nsidebar_position: ' + str(pos) + '\n---\n\n' + body.strip() + '\n'
    path.write_text(raw, encoding='utf-8')

def table(headers, data):
    return '| ' + ' | '.join(headers) + ' |\n| ' + ' | '.join(['---']*len(headers)) + ' |\n' + '\n'.join('| ' + ' | '.join(map(str,row)) + ' |' for row in data) + '\n'

def category(lang, rel, label, position):
    p = ROOTS[lang] / rel / '_category_.json'
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps({'label':label,'position':position,'link':{'type':'doc','id':'index'}},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

NODES=rows('nodes.tsv',9)
VARIANTS=rows('node-variants.tsv',4)
EVENTS=rows('events.tsv',8)
WIDGETS=rows('widgets.tsv',5)
BLUEPRINT=rows('blueprint-core.tsv',8)+rows('blueprint-widget.tsv',8)
COMMON=json.loads((DATA/'widget-common.json').read_text(encoding='utf-8'))
NODE_FIELDS=json.loads((DATA/'node-fields.json').read_text(encoding='utf-8'))
EVENT_NOTES=json.loads((DATA/'event-notes.json').read_text(encoding='utf-8'))
DEFAULTS={'number':0,'boolean':False,'string':'','json':None,'vec2':[0,0],'array':[],'object':{},'color':'#ffffff'}
FOCUS={'Button','CheckBox','Slider','EditableText','EditableTextBox','MultilineText','ComboBox','ListView','InventoryGrid','UserWidget'}
TEXT_TYPES={'Button','TextBlock','RichTextBlock','CheckBox','EditableText','EditableTextBox','MultilineText','ComboBox','ListView','InventoryGrid'}
TEXT_KEYS={'text','fontSize','fontFamily','fontAsset','fontSystemFace','fontWeight','fontStyle','textAlign','textVerticalAlign','lineHeight','textShadow','locKey'}
EXCLUDED={'bindings','itemVariants','eventSignals','resourceId','itemTemplate','inventorySource','stateVariable','mediaSource','fontSystemFace'}
CHANGED={'CheckBox':'boolean','Slider':'number','ComboBox':'string','EditableText':'string','EditableTextBox':'string','MultilineText':'string','InventoryGrid':'array'}

def relevant(typ,cap,key):
    # Static metadata projection of widgetPropertyRelevant, not a runtime API.
    if key in TEXT_KEYS: return typ in TEXT_TYPES
    if key in ('focusable','tabIndex'): return typ in FOCUS
    if key in ('spacing','dialogueBox'): return cap!='0'
    if key=='followDialog': return typ=='RichTextBlock'
    return key not in ('fxIn','fxOut','fxMs')

def data_type(value):
    if isinstance(value,bool):return 'boolean'
    if isinstance(value,(int,float)):return 'number'
    if isinstance(value,str):return 'string'
    if isinstance(value,list):return 'vec2' if len(value)==2 and all(isinstance(v,(int,float)) and not isinstance(v,bool) for v in value) else 'array'
    if value is None:return 'json'
    return 'object'

def property_type(typ,key,value):
    if key=='fontAsset':return 'asset:font'
    if key in ('assetId','bgImage'):return 'asset:'+('texture' if key=='bgImage' or typ=='Image' else 'audio' if typ=='AudioSource' else 'video')
    if key in ('items','options','icons'):return 'array'
    if key=='dragData':return 'json'
    return data_type(value)

def property_groups():
    groups=defaultdict(list)
    for typ,cap,overrides,_,_ in WIDGETS:
        for key,value in {**COMMON,**json.loads(overrides)}.items():
            if (typ=='AudioSource' and key not in ('assetId','volume','loop','muted','audioGroup','enabled')) or key in EXCLUDED or not relevant(typ,cap,key):continue
            kind=property_type(typ,key,value)
            if kind=='object' and key!='dragData':continue
            groups[(key,kind)].append(typ)
    return groups

GROUPS=property_groups()

def widget_events(typ):
    result={} if typ=='AudioSource' else {k:'pointer:object' for k in ['click','doubleClick','hovered','unhovered','pressed','released']}
    if typ in FOCUS: result.update({'focus':'','blur':''})
    if typ in CHANGED:result['changed']='value:'+CHANGED[typ]
    if typ=='ListView':result.update({'pick':'index:number','highlight':'index:number'})
    if typ=='InventoryGrid':result['move']='payload:object'
    for name in ['dragStart','dragMove','dragEnd','dragCancel','drop','dropRejected','longPress','swipe']:
        if typ!='AudioSource' and (typ not in ('Slider','EditableText','EditableTextBox','MultilineText','ComboBox','InventoryGrid') or name in ('drop','dropRejected')):result[name]='payload:object'
    if typ in ('AudioSource','VideoSurface'):
        for k in ['mediaChanged','mediaLoaded','mediaPlayed','mediaPaused','mediaStopped','mediaEnded','mediaError']:result[k]='state:object'
    return result

def ports(raw,lang):
    result=[]
    for part in raw.split():
        name,typ=part.split(':',1)
        typ,sep,default=typ.partition('=')
        value=default if sep else json_literal(DEFAULTS[typ]) if typ in DEFAULTS else '""' if typ.startswith('asset:') else '—'
        result.append([quoted(name),quoted(typ),quoted(value) if value!='—' else value])
    return result

def generate():
    assert len(NODES)==49 and len(EVENTS)==87 and len(WIDGETS)==31 and len(BLUEPRINT)==180
    for records in [NODES,EVENTS,WIDGETS,BLUEPRINT]:
        assert len({r[0] for r in records})==len(records)
        assert len({safe_id(r[0]) for r in records})==len(records)
    nodes={r[0]:r for r in NODES}
    for ident,base,*rest in NODES:
        assert base=='-' or base in nodes
        assert all(n in nodes for n in rest[-1].split(','))
    for lang in ROOTS:
        tr=lambda a,b:text(a,b,lang)
        # Reference entry points are populated, not placeholder categories.
        category(lang,'reference',tr('Technical reference','Referencia técnica'),8)
        for n,label,p in [('nodes',tr('Nodes','Nodos'),1),('events',tr('Event commands','Comandos de Events'),2),('widgets',tr('Widget controls','Controles Widget'),3),('blueprint',tr('Blueprint operations','Operaciones Blueprint'),4)]:
            category(lang,'reference/'+n,label,p)
        page(lang,'reference/index.md',tr('Technical reference','Referencia técnica'),tr('''This part is organized by the kind of entity being consulted. Nodes are scene entities; Events commands are instructions in a narrative event; Widget controls belong to a widget resource; Blueprint operations are typed graph descriptors. The identifiers are different namespaces.\n\n- [Scene nodes](nodes/index.md)\n- [Event commands](events/index.md)\n- [Widget controls](widgets/index.md)\n- [Blueprint operations](blueprint/index.md)\n- [Scripting API](api/index.md)\n\nThe current review snapshot describes the observed revision. It is not a declaration that every engine export is a supported scripting API.''','''Esta parte se organiza según la entidad consultada. Los nodos pertenecen a la escena; los comandos de Events son instrucciones de un evento narrativo; los controles Widget pertenecen a un recurso; las operaciones Blueprint son descriptores de grafos tipados. Sus identificadores pertenecen a espacios distintos.\n\n- [Nodos de escena](nodes/index.md)\n- [Comandos de Events](events/index.md)\n- [Controles Widget](widgets/index.md)\n- [Operaciones Blueprint](blueprint/index.md)\n- [API de scripting](api/index.md)\n\nLa revisión actual describe la referencia inspeccionada. No declara que toda exportación interna sea una API soportada de scripting.'''))
        groups=defaultdict(list)
        for row in NODES:groups[row[3]].append(row)
        group_names={'Structure':'Estructura','Physics':'Física','Geometry':'Geometría','Rendering':'Renderizado','Gameplay':'Gameplay','Animation':'Animación','Environment':'Entorno','Audio':'Audio','UI':'Interfaz','Network':'Red'}
        body=tr('Choose a node by responsibility, not by the shape of its editor icon. Compatibility records and specialized creation paths are distinguished from normal registered types.','Elige un nodo por su responsabilidad, no por la forma de su icono. Se distinguen registros de compatibilidad y flujos especializados de creación.')+'\n\n'
        for g,items in groups.items():
            body+='## '+tr(g,group_names[g])+'\n\n'+table([tr('Node','Nodo'),tr('Base identifier','Identificador base'),tr('Purpose','Propósito')],[[f'[{r[4]}]({safe_id(r[0])}.md)',quoted(r[1]),plain(r[6] if lang=='en' else r[7])] for r in items])+'\n'
        page(lang,'reference/nodes/index.md',tr('Node reference','Referencia de nodos'),body)
        for i,(ident,base,source,g,title,availability,en,es,related) in enumerate(NODES,2):
            body=tr(en,es)+'\n\n'+table([tr('Field','Campo'),tr('Value','Valor')],[[tr('Registry identifier','Identificador de registro'),quoted(ident)],[tr('Base type','Tipo base'),f'[{nodes[base][4]}]({safe_id(base)}.md)' if base!='-' else tr('None','Ninguno')],[tr('Category','Categoría'),tr(g,group_names[g])]])
            if availability=='legacy':body+='\n'+tr('**Compatibility:** this type has `creatable: false`. Do not use it as a normal Add Node entry for new scenes.','**Compatibilidad:** este tipo tiene `creatable: false`. No lo utilices como entrada normal de Add Node en escenas nuevas.')+'\n'
            if availability=='special':body+='\n'+tr('**Creation:** use the specialized scene-link or terrain workflow, rather than assuming a generic node creation operation.','**Creación:** utiliza el flujo especializado de vínculo de escena o terreno, sin asumir una operación genérica de alta.')+'\n'
            variants=[r for r in VARIANTS if r[0]==ident]
            if variants:body+='\n## '+tr('Variants','Variantes')+'\n\n'+table([tr('Identifier','Identificador'),tr('Purpose','Propósito')],[[quoted(r[1]),plain(tr(r[2],r[3]))] for r in variants])
            if ident in NODE_FIELDS:
                body+='\n## '+tr('Selected declared fields','Campos declarados seleccionados')+'\n\n'+table([tr('Field','Campo'),tr('Initial value','Valor inicial'),tr('Purpose','Propósito')],[[quoted(k),quoted(v),plain(note.split(' / ',1)[0 if lang=='en' else 1])] for k,v,note in NODE_FIELDS[ident]])+'\n'+tr('These are the observed model or creation defaults, not an exhaustive Inspector or runtime property list. Inherited fields remain documented on the base type.','Son los valores observados del modelo o creación, no una lista exhaustiva de propiedades del Inspector o Runtime. Los campos heredados se documentan en el tipo base.')+'\n'
            body+='\n## '+tr('Lifecycle','Ciclo de vida')+'\n\n'+tr('Registered nodes inherit the common lifecycle signal metadata. See [node lifecycle](../../fundamentals/execution-order.md) for activation, processing and exit order.','Los nodos registrados heredan metadatos comunes de señales de ciclo de vida. Consulta el [ciclo de vida](../../fundamentals/execution-order.md) para conocer activación, procesamiento y salida.')+'\n'
            if ident=='area3d':body+='\n'+tr('Its own native signals are `body_entered`, `body_exited`, `area_entered` and `area_exited`. They are emitted by Jolt/NodeSpatialRuntime during physics, when monitoring is active and the corresponding body or monitorable area is detected. The declared `event` argument has fields `areaId`, `type` and `id`.','Sus señales nativas propias son `body_entered`, `body_exited`, `area_entered` y `area_exited`. Jolt/NodeSpatialRuntime las emite durante física, con monitorización activa y detección del cuerpo o área monitorizable correspondiente. El argumento declarado `event` tiene campos `areaId`, `type` e `id`.')+'\n'
            if ident=='node':body+='\n'+tr('Common signal metadata: `ready`, `tree_entered`, `tree_exiting`, `tree_exited`, and `animation_finished(clipName: string)` for the natural completion of a node-owned clip. A native signal descriptor does not imply that the node has an active clip or that a script is attached.','Metadatos de señales comunes: `ready`, `tree_entered`, `tree_exiting`, `tree_exited` y `animation_finished(clipName: string)` al finalizar naturalmente un clip perteneciente al nodo. Un descriptor de señal nativa no implica que el nodo tenga un clip activo o script asociado.')+'\n'
            if ident=='audio':body+='\n'+tr('The additional native signal `finished` is tied to natural audio completion.','La señal nativa adicional `finished` corresponde a finalización natural del audio.')+'\n'
            body+='\n## '+tr('Related nodes','Nodos relacionados')+'\n\n'+', '.join(f'[{nodes[n][4]}]({safe_id(n)}.md)' for n in related.split(','))+'.\n'
            page(lang,'reference/nodes/'+safe_id(ident)+'.md',title,body,i)
        groups=defaultdict(list)
        for r in EVENTS:groups[r[1]].append(r)
        group_es={'Messages':'Mensajes','Flow':'Flujo','Data':'Datos','Advanced':'Avanzado','Scene and interaction':'Interacción y escena','Characters and inventory':'Personajes e inventario','Movement':'Movimiento','Audio':'Audio','Animation':'Animación','World':'Mundo'}
        body=tr('The event command is selected by its code; the parameter names below come from the contractual command matrix. A parameter type here describes the editor selector, not necessarily a JavaScript argument type. Options can be conditional.','El comando se identifica por su código; los parámetros proceden de la matriz contractual. Su tipo describe el selector editorial, no necesariamente un tipo de argumento JavaScript. Las opciones pueden ser condicionales.')+'\n\n'+tr('See [Century Events](../../systems/events.md) for the execution model.','Consulta [Century Events](../../systems/events.md) para el modelo de ejecución.')+'\n'
        for g,items in groups.items():body+='\n## '+tr(g,group_es[g])+'\n\n'+table([tr('Command','Comando'),tr('Code','Código')],[[f'[{tr(r[2],r[3])}]({safe_id(r[0])}.md)',quoted(r[0])] for r in items])
        page(lang,'reference/events/index.md',tr('Event command reference','Referencia de comandos de Events'),body)
        for i,(ident,group,en_title,es_title,en,es,isa,param) in enumerate(EVENTS,2):
            body=tr(en,es)+'\n\n'+tr('Command code: ','Código: ')+quoted(ident)+'.\n\n'+tr('Category: ','Categoría: ')+tr(group,group_es[group])+'.\n\n## '+tr('Authoring parameters','Parámetros de autoría')+'\n\n'
            records=[]
            for item in param.split():
                key,tail=item.split(':',1);typ,sep,options=tail.partition('=')
                records.append([quoted(key),quoted(typ),', '.join(quoted(v) if v else tr('(empty)','(vacío)') for v in options.split('|')) if sep else '—'])
            if records:body+=table([tr('Parameter','Parámetro'),tr('Selector','Selector'),tr('Declared options','Opciones declaradas')],records)+'\n'+tr('The table combines the original command matrix with inspected current registry additions. Parameters are not all visible simultaneously. Defaults not inspected are not inferred.','La tabla combina la matriz original con incorporaciones del registro actual inspeccionadas. No todos los parámetros son visibles simultáneamente. No se infieren valores iniciales no inspeccionados.')+'\n'
            else:body+=tr('No parameters are declared for this command.','Este comando no declara parámetros.')+'\n'
            if ident in EVENT_NOTES:body+='\n'+EVENT_NOTES[ident][0 if lang=='en' else 1]+'\n'
            body+='\n## '+tr('Compilation','Compilación')+'\n\n'+tr('Instruction classes recorded by the matrix: ','Clases de instrucciones registradas por la matriz: ')+', '.join(quoted(s) for s in isa.split(','))+'. '+tr('This is not a fixed bytecode listing for every enclosing program.','No es un listado fijo de bytecode para cualquier programa que lo contenga.')+'\n'
            if 'HOST_CALL' in isa:body+='\n'+tr('This instruction delegates the world operation to the engine host. A valid target or resource remains necessary when the command requires one.','Esta instrucción delega la operación sobre el mundo al host. Un objetivo o recurso válido sigue siendo necesario cuando el comando lo requiere.')+'\n'
            page(lang,'reference/events/'+safe_id(ident)+'.md',tr(en_title,es_title),body,i)
        body=tr('A widget control belongs to a resource hierarchy. Child capacity, specialized defaults and Blueprint event signatures are distinct from the scene Widget node. See [Widget layout](../../systems/widgets.md).','Un control Widget pertenece a la jerarquía de un recurso. Capacidad de hijos, valores específicos y firmas de eventos Blueprint son distintos del nodo Widget de escena. Consulta [layout de Widgets](../../systems/widgets.md).')+'\n\n'+table([tr('Control','Control'),tr('Child capacity','Capacidad de hijos'),tr('Purpose','Propósito')],[[f'[{r[0]}]({safe_id(r[0])}.md)',tr('Multiple','Múltiples') if r[1]=='many' else r[1],plain(tr(r[3],r[4]))] for r in WIDGETS])
        body+='\n'+tr('[Common model properties](common-properties.md)','[Propiedades comunes del modelo](common-properties.md)')+'\n'
        page(lang,'reference/widgets/index.md',tr('Widget control reference','Referencia de controles Widget'),body)
        page(lang,'reference/widgets/common-properties.md',tr('Common model properties','Propiedades comunes del modelo'),tr('These are common model defaults. Applicability, specialized overrides, normalization and layout ownership determine the effective value of a specific control.','Son valores comunes del modelo. Aplicabilidad, sobrescrituras específicas, normalización y autoridad del layout determinan el valor efectivo de un control.')+'\n\n'+table([tr('Property','Propiedad'),tr('Initial value','Valor inicial')],[[quoted(k),quoted(json_literal(v))] for k,v in COMMON.items()]),100)
        for i,(typ,cap,overrides,en,es) in enumerate(WIDGETS,2):
            specific=json.loads(overrides)
            body=tr(en,es)+'\n\n'+tr('Direct child capacity: ','Capacidad de hijos directos: ')+(tr('multiple','múltiples') if cap=='many' else cap)+'.\n\n## '+tr('Type-specific initial properties','Propiedades iniciales específicas')+'\n\n'
            body+=table([tr('Property','Propiedad'),tr('Declared initial value','Valor inicial declarado')],[[quoted(k),quoted(json_literal(v))] for k,v in specific.items()]) if specific else tr('No type-specific overrides are declared; the control uses the common model defaults.','No declara valores específicos; el control utiliza los valores comunes del modelo.')+'\n'
            body+='\n## '+tr('Blueprint events','Eventos Blueprint')+'\n\n'+table([tr('Event','Evento'),tr('Data outputs','Salidas de datos')],[[quoted(k),quoted(v) if v else '—'] for k,v in widget_events(typ).items()])
            body+='\n'+tr('The table lists registered descriptors; delivery of a particular event requires an eligible control and runtime input or media state.','La tabla enumera descriptores registrados; la entrega de un evento concreto requiere un control elegible y el estado de entrada o multimedia correspondiente.')+'\n\n## '+tr('Related property operations','Operaciones de propiedades relacionadas')+'\n\n'
            links=[f'[{key}](../blueprint/property-{safe_id(key+":"+kind)}.md)' for (key,kind),types in GROUPS.items() if typ in types]
            body+=', '.join(links)+'.\n' if links else tr('No generated property descriptors for this type.','No hay descriptores generados de propiedades para este tipo.')+'\n'
            page(lang,'reference/widgets/'+safe_id(typ)+'.md',typ,body,i)
        body=tr('Blueprint separates flow connections from typed data. The static descriptors below include core operations and explicit Widget consumer operations. The consumer also derives property operations and resource-dependent descriptors; consult the corresponding families.','Blueprint separa conexiones de flujo y datos tipados. Los descriptores estáticos incluyen núcleo y operaciones explícitas del consumidor Widget. El consumidor también deriva operaciones de propiedades y descriptores dependientes del recurso; consulta sus familias.')+'\n\n'+tr('See [Blueprint fundamentals](../../systems/blueprint.md) before authoring a graph.','Consulta [fundamentos de Blueprint](../../systems/blueprint.md) antes de crear un grafo.')+'\n'
        groups=defaultdict(list)
        for r in BLUEPRINT:groups[r[2]].append(r)
        for g,items in groups.items():body+='\n## '+g+'\n\n'+table([tr('Operation','Operación'),tr('ID','ID'),tr('Kind','Clase')],[[f'[{r[1]}]({safe_id(r[0])}.md)',quoted(r[0]),quoted(r[3])] for r in items])
        body+='\n## '+tr('Property families','Familias de propiedades')+'\n\n'+table([tr('Property','Propiedad'),tr('Value type','Tipo de valor')],[[f'[{key}](property-{safe_id(key+":"+kind)}.md)',quoted(kind)] for key,kind in GROUPS])+'\n\n'+tr('[Resource-dependent descriptors](dynamic.md)','[Descriptores dependientes del recurso](dynamic.md)')+'\n'
        page(lang,'reference/blueprint/index.md',tr('Blueprint operation reference','Referencia de operaciones Blueprint'),body)
        for i,(ident,title,category_name,kind,inputs,outputs,en,es) in enumerate(BLUEPRINT,2):
            body=tr(en,es).replace('{0}','`{0}`')+'\n\n'+table([tr('Field','Campo'),tr('Value','Valor')],[[tr('Identifier','Identificador'),quoted(ident)],[tr('Category','Categoría'),category_name],[tr('Kind','Clase'),quoted(kind)]])
            for raw,heading in [(inputs,tr('Input pins','Pins de entrada')),(outputs,tr('Output pins','Pins de salida'))]:
                body+='\n## '+heading+'\n\n'
                body+=table([tr('Pin','Pin'),tr('Type','Tipo'),tr('Descriptor default','Valor inicial del descriptor')],ports(raw,lang)) if raw else tr('No pins in this direction.','No hay pins en esta dirección.')+'\n'
            if ident in {'math.add','math.multiply','math.min','math.max','logic.and','logic.or','logic.xor'}:
                body+='\n'+tr('Configure `operandCount` between 2 and 32. Further inputs are `operand3`, `operand4` and so on. The original two ports keep their original defaults.','Configura `operandCount` entre 2 y 32. Las entradas adicionales son `operand3`, `operand4` y sucesivas. Los dos ports originales conservan sus valores iniciales.')+'\n'
            page(lang,'reference/blueprint/'+safe_id(ident)+'.md',title,body,i)
        for i,((key,kind),types) in enumerate(GROUPS.items(),len(BLUEPRINT)+2):
            body=tr('These operations are generated as a pair by the Widget consumer. The target is a live control reference, not a control name or a serialized identifier.','El consumidor Widget genera estas operaciones como pareja. Target es una referencia viva de control, no un nombre de control ni un identificador serializado.')+'\n\n'+table([tr('Operation','Operación'),tr('Identifier','Identificador'),tr('Kind','Clase')],[['Get',quoted(f'widget.get:{key}:{kind}'),'pure'],['Set',quoted(f'widget.set:{key}:{kind}'),'effect']])+'\n'
            body+='\n## '+tr('Signatures','Firmas')+'\n\n'+table([tr('Operation','Operación'),tr('Inputs','Entradas'),tr('Outputs','Salidas')],[['Get',quoted('target:control:'+ '|'.join(types)),quoted('value:'+kind)],['Set',quoted('in:exec')+', '+quoted('target:control:'+ '|'.join(types))+', '+quoted('value:'+kind),quoted('then:exec')]])+'\n'
            body+='\n## '+tr('Target controls','Controles objetivo')+'\n\n'+', '.join(f'[{t}](../widgets/{safe_id(t)}.md)' for t in types)+'.\n'
            if key in ('width','height'):body+='\n'+tr('The layout owner still determines which dimensions are editable. A fixed Canvas dimension is owned by its slot; the control property is not always the final measured size.','La autoridad del layout sigue determinando qué dimensiones son editables. Una dimensión fija de Canvas pertenece al slot; la propiedad del control no siempre es su tamaño medido final.')+'\n'
            body+='\n'+tr('A compatible target type is necessary but does not establish that every particular instance or layout permits the write.','Un tipo objetivo compatible es necesario, pero no establece que toda instancia o layout permita la escritura.')+'\n'
            page(lang,'reference/blueprint/property-'+safe_id(key+':'+kind)+'.md',tr('Get / Set ','Get / Set ')+key,body,i)
    return {'node_entries':len(NODES),'event_entries':len(EVENTS),'widget_entries':len(WIDGETS),'static_blueprint_entries':len(BLUEPRINT),'blueprint_property_pairs':len(GROUPS)}

if __name__=='__main__':
    print(json.dumps(generate(),ensure_ascii=False,indent=2))
