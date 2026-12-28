# @author: ArielByx
# Fecha: 27/12/2026
# Descripcion del archivo: Construcción determinista del corto de terror del tutorial, inicial y terminado, en dos idiomas.
import base64, importlib.util, io, json, math, random, struct, wave, zipfile
from pathlib import Path
spec = importlib.util.spec_from_file_location('example', Path(__file__).with_name('build-example.py'))
ex = importlib.util.module_from_spec(spec); spec.loader.exec_module(ex)
node, mesh, cmd, page, event = ex.node, ex.mesh, ex.cmd, ex.page, ex.event
ROOT, OUT, SRC = ex.ROOT, ex.OUT, ex.ROOT/'examples/midnight'
SCENE = 'house'
TEXT = {
    'en': dict(title='Alone Until Midnight', lock='Lock the back door in the kitchen.', fuse='Reset the fuse box at the west end of the hall.', hide='HIDE. Wardrobe, bedroom.',
        cap1='Friday, 11:40 p.m.', cap2='Your parents are out until midnight.', cap3='You are home alone.',
        mum='Mum', stranger='Unknown number', msg1='We are leaving the restaurant. Did you lock the back door?', msg2='Please check it. The one in the kitchen.',
        locked='Locked.', msg3='I saw you lock it.', msg4='You should have looked outside first.', dark='The power is out.', cap4='The lock. Someone is turning the lock.', cap5='Hide.',
        cap6='Do not breathe.', cap7='He is right there.', cap8='The sirens came at 11:58.', end='You survived the night. End of the tutorial.', dead='He found you',
        controls='WASD  Move    Mouse  Look    E  Interact    Tab  Phone', actor='You', names=['Opening','Lock the door','Fuse box','Hide','Caught']),
    'es': dict(title='Solo hasta medianoche', lock='Cierra la puerta trasera, en la cocina.', fuse='Sube los plomos, al fondo oeste del pasillo.', hide='ESCÓNDETE. Armario, dormitorio.',
        cap1='Viernes, 23:40.', cap2='Tus padres no vuelven hasta medianoche.', cap3='Estás solo en casa.',
        mum='Mamá', stranger='Número desconocido', msg1='Salimos ya del restaurante. ¿Has cerrado la puerta de atrás?', msg2='Compruébalo, por favor. La de la cocina.',
        locked='Cerrada.', msg3='Te he visto cerrarla.', msg4='Tendrías que haber mirado fuera antes.', dark='Se ha ido la luz.', cap4='La cerradura. Alguien está girando la cerradura.', cap5='Escóndete.',
        cap6='No respires.', cap7='Está justo ahí.', cap8='Las sirenas llegaron a las 23:58.', end='Has sobrevivido a la noche. Fin del tutorial.', dead='Te ha encontrado',
        controls='WASD  Mover    Ratón  Mirar    E  Interactuar    Tab  Móvil', actor='Tú', names=['Apertura','Cerrar la puerta','Caja de plomos','Esconderse','Atrapado']),
}

# --- Geometría -------------------------------------------------------------
objects = []
def solid(ident, pos, size, color):
    # Todas las piezas fijas comparten un cuerpo: una forma y una malla por pieza.
    objects.append(node(ident+'-shape','collisionshape3d',parent='house-body',position=pos,kind='box',props={'shape':{'type':'BoxShape3D','size':list(size)},'disabled':False,'affectNavigation':True}))
    objects.append(mesh(ident,'house-body',pos,size,color))
def folder(ident, name): objects.append(node(ident,'node3d',name=name,mobility='Movable'))
def deco(ident, pos, size, color, parent='decor', mobility='Static'): objects.append(mesh(ident,parent,pos,size,color,mobility))
def wall(ident, axis, at, a, b, gaps=(), color='#8d8a80', h=2.7, t=.16):
    cuts = sorted(gaps); start = a; n = 0
    def piece(u0,u1,y0,y1):
        nonlocal n
        if u1-u0 < .01 or y1-y0 < .01: return
        n += 1; mid=(u0+u1)/2; size=u1-u0
        pos=(mid,(y0+y1)/2,at) if axis=='x' else (at,(y0+y1)/2,mid)
        solid(f'{ident}-{n}',pos,(size,y1-y0,t) if axis=='x' else (t,y1-y0,size),color)
    for g0,g1,y0,y1 in cuts:
        piece(start,g0,0,h); piece(g0,g1,0,y0); piece(g0,g1,y1,h); start=g1
    piece(start,b,0,h)

def house():
    folder('decor','Decor')
    objects.append(node('house-body','staticbody3d',name='House',props={'friction':.5,'restitution':0,'affectNavigation':True},mobility='Static'))
    solid('floor',(0,-.1,0),(12.2,.2,12.2),'#6b5846'); solid('ground',(0,-.2,0),(40,.2,40),'#2c3a26')
    solid('ceiling',(0,2.78,0),(12.2,.16,12.2),'#77746c'); deco('roof',(0,3.0,0),(13,.3,13),'#3a2a28')
    wall('north','x',-6,-6,6,[(-5,-4,0,2.1),(-2.4,-1.2,1,2)]); wall('south','x',6,-6,6,[(-1.2,1.2,.9,2.1)])
    wall('west','z',-6,-6,6); wall('east','z',6,-6,6)
    wall('hall-north','x',-1,-6,6,[(-3.6,-2.4,0,2.1),(2.4,3.6,0,2.1)]); wall('hall-south','x',1,-6,6,[(-.7,.7,0,2.1)])
    wall('divider','z',0,-6,-1)
    deco('front-door',(5.88,1.05,0),(.1,2.1,1),'#5b3a29')
    # Cocina
    solid('counter',(-.5,.45,-4),(.9,.9,3.4),'#c9c3b4'); solid('fridge',(-5.55,.95,-2),(.8,1.9,.8),'#c7ccd0'); solid('kitchen-table',(-3,.38,-3.4),(1.2,.76,.8),'#7a5a3c')
    deco('kitchen-glass',(-1.8,1.5,-6),(1.2,1,.03),'#16202c')
    # Dormitorio
    solid('bed',(1.2,.28,-4.6),(1.7,.56,2.2),'#48566e'); deco('pillow',(1.2,.62,-5.4),(1.2,.14,.5),'#d8d6cf')
    solid('wardrobe-back',(5.8,1.1,-4.4),(.12,2.2,1.6),'#4b3423'); solid('wardrobe-left',(5.45,1.1,-5.2),(.7,2.2,.08),'#4b3423'); solid('wardrobe-right',(5.45,1.1,-3.6),(.7,2.2,.08),'#4b3423'); solid('wardrobe-top',(5.45,2.2,-4.4),(.8,.08,1.68),'#4b3423')
    for i in range(6): deco(f'wardrobe-slat-{i+1}',(5.1,.35+i*.34,-4.4),(.05,.2,1.5),'#5c412c')
    solid('wardrobe-front',(5.05,.1,-4.4),(.06,.2,1.5),'#4b3423')
    objects.append(node('wardrobe-block','collisionshape3d',parent='house-body',position=(5.1,1.1,-4.4),kind='box',props={'shape':{'type':'BoxShape3D','size':[.1,2.2,1.6]},'disabled':False,'affectNavigation':True}))
    # Salón
    solid('sofa',(3,.35,4.9),(2.2,.7,.9),'#54443f'); solid('sofa-back',(3,.75,5.4),(2.2,.6,.2),'#54443f'); solid('coffee-table',(3,.2,3.4),(1.1,.4,.6),'#7a5a3c')
    solid('tv-stand',(3,.25,1.4),(1.6,.5,.4),'#3b3029'); deco('tv',(3,.95,1.35),(1.3,.76,.06),'#8fb6d8'); solid('bookcase',(-5.6,1,3.6),(.5,2,1.8),'#5c412c')
    # Exterior
    deco('path',(0,-.08,12),(1.6,.04,11),'#6c675e'); deco('lamp-post',(4,1.6,12),(.1,3.2,.1),'#4b4f52')
    for i in range(9): deco(f'fence-{i+1}',(-12+i*3,.4,16),(.12,1,.12),'#5c4a38')
    deco('fence-rail',(0,.7,16),(24,.1,.06),'#5c4a38')
    # Caja de plomos
    deco('fuse-box',(-5.88,1.45,0),(.1,.6,.45),'#9aa0a4'); deco('fuse-lever',(-5.8,1.4,0),(.06,.16,.05),'#c2392f','decor','Movable')
    # Puerta trasera: el pivote es el nodo; la hoja cuelga desplazada.
    objects.append(node('back-door','node3d',position=(-5,0,-6),mobility='Movable')); deco('back-door-leaf',(.5,1.05,0),(1,2.1,.06),'#6d7f73','back-door','Movable'); deco('back-door-knob',(.9,1.05,.06),(.07,.07,.07),'#d2ac56','back-door','Movable')
    objects.append(node('back-door-shape','collisionshape3d',parent='house-body',position=(-4.5,1.05,-6),kind='box',props={'shape':{'type':'BoxShape3D','size':[1,2.1,.1]},'disabled':False,'affectNavigation':True}))
def lights():
    folder('lights','Lights')
    def lamp(i,p,kind,e,rng,color,rot=(0,0,0),parent='lights',angle=45):
        o=ex.light(i,p,kind,e,rot); o['color']=color; o['light']['range']=rng; o['light']['spotAngle']=angle; o['parentId']=parent; objects.append(o); return o
    lamp('living-light',(1,2.4,3.6),'omni',1.7,8,'#ffd9a0'); lamp('hall-light',(0,2.4,0),'omni',1.2,7,'#ffe2b8')
    lamp('kitchen-light',(-3,2.4,-3.5),'omni',1.6,7,'#fff0d2'); lamp('bedroom-light',(3,2.4,-3.5),'omni',1.3,7,'#ffd2a8')
    lamp('street-light',(4,3.2,12),'omni',2,14,'#ffc27a'); lamp('moon',(0,10,-10),'directional',.22,14,'#8fa8d8',(-50,160,0))
    lamp('yard-light',(-6.4,2.5,-8.6),'omni',2.2,9,'#9db4dc'); lamp('mask-light',(.5,1.95,-1.1),'omni',.75,2.6,'#b9c8e6',parent='intruder')
    lamp('police-red',(-3,1.5,14),'omni',0,16,'#ff2a2a'); lamp('police-blue',(3,1.5,14),'omni',0,16,'#2a5bff')
def intruder():
    objects.append(node('intruder','node3d',name='Intruder',position=(-4.5,0,-9),mobility='Movable'))
    objects[-1]['rotation']=[0,180,0]
    for i,p,s,c in [('body',(0,1.12,0),(.5,.68,.28),'#343840'),('hood',(0,1.64,.02),(.32,.34,.32),'#2a2d34'),('mask',(0,1.62,-.155),(.2,.25,.03),'#d9d4c6'),('eye-left',(-.05,1.65,-.175),(.045,.03,.01),'#050505'),('eye-right',(.05,1.65,-.175),(.045,.03,.01),'#050505'),('arm-left',(-.32,1.1,0),(.13,.66,.16),'#343840'),('arm-right',(.32,1.1,0),(.13,.66,.16),'#343840')]: deco('intruder-'+i,p,s,c,'intruder','Movable')
    for side,x in [('left',-.13),('right',.13)]:
        objects.append(node('intruder-leg-'+side,'node3d',parent='intruder',position=(x,.8,0),mobility='Movable')); deco(f'intruder-leg-{side}-mesh',(0,-.4,0),(.18,.8,.2),'#3b4048','intruder-leg-'+side,'Movable')
def player():
    objects.append(node('player','characterbody3d',name='Player',position=(1.2,.05,3.4),props={'velocity':[0,0,0],'maxSlopeAngle':50,'stepHeight':.35,'floorSnap':.5,'gravity':9.81,'mass':80},mobility='Movable'))
    objects[-1]['scriptIds']=['player-script']; objects[-1]['rotation']=[0,20,0]
    objects.append(node('player-capsule','collisionshape3d',parent='player',position=(0,0,0),kind='capsule',props={'shape':{'type':'CapsuleShape3D','radius':.32,'height':1.8},'disabled':False,'affectNavigation':True}))
    objects.append(node('player-camera','camera',parent='player',position=(0,1.6,0),props={'main':True,'fov':85,'fovAxis':'horizontal'},mobility='Movable'))
    torch=ex.light('flashlight',(.15,1.45,-.1),'spot',1.1); torch.update(parentId='player',color='#eaf2ff'); torch['light'].update(range=14,spotAngle=30); objects.append(torch)
    objects.append(node('hud-widget','widget',parent='player',props={'cameraMode':'specific','cameraId':'player-camera','space':'screen','visible':True,'opacity':1,'enabled':True,'entries':[{'id':'hud-entry','resourceId':'goal-hud','zOrder':20,'enabled':True,'visible':True,'interactive':False,'inputMode':'game','pause':False}]}))

SOUNDS = {'wind':.7,'hum':.5,'switch':.9,'creak':.9,'sting':.95,'heart':1,'siren':.7}
def sources():
    folder('sounds','Sounds')
    for name,volume in SOUNDS.items():
        objects.append(node(name+'-sound','audio',name=name.title(),parent='sounds',position=(0,0,0),props={'clip':'snd-'+name,'group':'sfx','volume':volume,'pitch':1,'loop':False,'playOnStart':False,'mode':'ui'},mobility='Movable'))

# --- Cámaras y cinemáticas -------------------------------------------------
def look(p, q):
    dx,dy,dz=[q[i]-p[i] for i in range(3)]
    return [round(math.degrees(math.atan2(dy,math.hypot(dx,dz))),2),round(math.degrees(math.atan2(-dx,-dz)),2),0]
CAMERAS = { # nombre: (posición, punto al que mira, campo de visión, padre)
    'cam-street':((-5,1.4,15.2),(0,1.5,5),60,None),'cam-hall':((5.4,1.9,.3),(-6,1.2,0),70,None),'cam-living':((-1.4,1.5,2),(3,.7,4.6),65,None),
    'cam-fuse':((-4.9,1.55,.35),(-5.9,1.42,0),55,None),'cam-yard':((-7.2,1.7,-11.6),(-4.4,1.2,-6),60,None),'cam-kitchen':((-1.3,1.7,-1.6),(-4.6,1.1,-6),65,None),
    'cam-mask':((.05,1.6,-.95),(0,1.62,0),50,'intruder'),'cam-low':((.3,.75,-1.15),(0,1.5,0),65,'intruder'),
    'cam-wardrobe':((5.5,1.5,-4.4),(2.6,1.1,-2.6),70,None),'cam-corner':((.4,2.4,-1.4),(5,1,-4.4),75,None),'cam-end':((-7,2.6,18),(1,1.4,5),60,None)}
def cameras():
    for name,(p,q,fov,parent) in CAMERAS.items():
        o=node(name,'camera',parent=parent,position=p,props={'main':False,'fov':fov,'fovAxis':'horizontal'},mobility='Movable'); o['rotation']=look(p,q); objects.append(o)
seq = 0
def uid(): 
    global seq; seq += 1; return f'k{seq}'
def cuts(total,*rows):
    # Un plano por cámara: el clip fija el montaje y sus dos claves la fuente, igual que «Añadir plano de cámara».
    keys=[]; clips=[]
    for n,(t,name) in enumerate(rows):
        a,b=[{'id':uid(),'t':n*2+e,'mode':'camera3d','pos':[0,2,5],'rot':[0,0,0],'fov':70,'node':name,'sceneId':SCENE,'ease':['inOut','cut'][e]} for e in (0,1)]
        end=rows[n+1][0] if n+1<len(rows) else total
        keys+=[a,b]; clips.append({'id':uid(),'name':name,'from':a['id'],'to':b['id'],'start':t,'duration':round(end-t,5),'in':0,'out':1,'retime':True})
    return [{'id':uid(),'kind':'camera','name':'Camera shots','muted':False,'locked':False,'path':'linear','clipOnly':True,'keys':keys,'clips':clips}]
def move(target,prop,*rows): return {'id':uid(),'kind':'node','name':f'{target} {prop}','muted':False,'locked':False,'node':target,'byId':True,'sceneId':SCENE,'prop':prop,'keys':[{'id':uid(),'t':r[0],'v':r[1],'ease':r[2] if len(r)>2 else 'linear'} for r in rows]}
def sounds(*rows):
    # Una pista por AudioSource: el nodo conserva clip, volumen y salida; la clave solo dice cuándo.
    return [{'id':uid(),'kind':'audio','name':source.title(),'muted':False,'locked':False,'node':source+'-sound','byId':True,'sceneId':SCENE,'keys':[{'id':uid(),'t':t,'action':'play','offset':0,'duration':0,'fade':0,'fadeIn':0,'fadeOut':0} for t,s in rows if s==source]} for source in dict.fromkeys(s for _,s in rows)]
def captions(*rows): return {'id':uid(),'kind':'commands','name':'Subtitles','muted':False,'locked':False,'keys':[{'id':uid(),'t':t,'name':s[:24],'list':[cmd(uid(),'caption',text=s,seconds=d,pos='bottom',wait=False)],'block':False,'essential':False} for t,s,d in rows]}
def timeline(ident,name,duration,tracks): return {'id':ident,'name':name,'folder':'Assets/Timelines','duration':duration,'fps':30,'loop':False,'lockPlayer':True,'skippable':True,'letterbox':12,'cameraDefault':'main','tracks':tracks,'groups':[],'markers':[],'cameraExit':{k:{'to':'previous'} for k in ['natural','stop','skip','interrupted']}}
def dolly(name,t0,t1,delta):
    p=CAMERAS[name][0]; return move(name,'position',(t0,list(p),'inOut'),(t1,[round(p[i]+delta[i],3) for i in range(3)]))
def timelines(x):
    return [
        timeline('opening','Opening',12,[*cuts(12,(0,'cam-street'),(4.5,'cam-hall'),(8,'cam-living')),dolly('cam-street',0,4.5,(2.6,0,-1.6)),dolly('cam-hall',4.5,8,(-1.8,0,0)),dolly('cam-living',8,12,(.9,-.1,.5)),captions((.8,x['cap1'],3),(4.8,x['cap2'],2.8),(8.6,x['cap3'],2.8)),*sounds((0,'wind'),(4.5,'hum'))]),
        timeline('break-in','Break in',10,[*cuts(10,(0,'cam-fuse'),(1.6,'cam-yard'),(4.4,'cam-kitchen'),(8,'cam-mask')),move('intruder','position',(0,[-4.5,0,-9]),(1.6,[-4.5,0,-9]),(3.8,[-4.5,0,-6.7]),(5.8,[-4.5,0,-6.7]),(7.8,[-4.5,0,-4.8]),(10,[-4.5,0,-4.8])),move('intruder','rotation',(0,[0,180,0]),(10,[0,180,0])),move('back-door','rotation',(0,[0,0,0]),(4.8,[0,0,0],'inOut'),(6,[0,-100,0])),captions((2,x['cap4'],2.2),(8.2,x['cap5'],1.6)),*sounds((.4,'switch'),(1.8,'wind'),(4.6,'creak'),(8,'sting'))]),
        timeline('caught','Caught',3.6,[*cuts(3.6,(0,'cam-low'),(1.1,'cam-mask')),*sounds((0,'sting'),(1.1,'heart'))]),
        timeline('hidden','Hidden',17,[*cuts(17,(0,'cam-wardrobe'),(8,'cam-corner'),(12.6,'cam-end')),move('intruder','position',(0,[3,0,0]),(2.6,[3,0,-2.2]),(5,[4.1,0,-4]),(9.4,[4.1,0,-4]),(12.4,[3,0,-1.4]),(17,[3,0,0])),move('intruder','rotation',(0,[0,0,0]),(2.6,[0,0,0]),(3.2,[0,-32,0]),(5,[0,-32,0]),(5.8,[0,-90,0]),(9,[0,-90,0]),(9.6,[0,-203,0]),(17,[0,-203,0])),dolly('cam-end',12.6,17,(2,0,-1)),
            move('police-red','light.energy',*[(8.6+i*.35,3 if i%2 else 0,'cut') for i in range(24)]),move('police-blue','light.energy',*[(8.6+i*.35,0 if i%2 else 3,'cut') for i in range(24)]),captions((.5,x['cap6'],2.4),(5.2,x['cap7'],2.4),(13,x['cap8'],3.4)),*sounds((0,'heart'),(3,'heart'),(6,'heart'),(8.6,'siren'),(12.6,'siren'))]),
    ]
def sound(i,clip,v=.8): return cmd(i,'sound',clip=clip,group='sfx',volume=v,pitch=1,loop=False,wait=False)
def wait(i,s): return cmd(i,'wait',seconds=s)
def script(i,code): return {'id':i,'code':'script','p':{'code':code},'b':{}}
def play(i,name): return cmd(i,'timeline',timeline=name,wait=True,speed=1,**{'from':0})
def message(i,chat,name,text): return script(i,f"game.messages.send({json.dumps(chat)}, {json.dumps(text,ensure_ascii=False)}, {{ name: {json.dumps(name,ensure_ascii=False)} }})")
def events(x):
    def mark(i): return cmd(i,'selfSwitch',ch='A',value='on')
    def idle(i,cond=None):
        p=page(i,[],cond,False); p['trigger']='signal'; return p
    done=lambda i: idle(i,{'self':'A'})
    def thought(i,value,seconds):
        c=ex.dialog(i,value); c['p'].update(playerInput='free',seconds=seconds,wait=True); return c
    def free(p):
        # Los avisos del móvil no detienen al jugador.
        p.setdefault('options',{})['during']='free'; return p
    opening=page('opening-1',[cmd('o1','fade',dir='out',seconds=0,color='#000000'),cmd('o2','fade',dir='in',seconds=1.5,color='#000000'),play('o3','opening'),wait('o4',1),message('o5','mum',x['mum'],x['msg1']),wait('o6',3),message('o7','mum',x['mum'],x['msg2']),mark('o8')],None,False); opening['trigger']='auto'
    lock=page('door-1',[sound('d1','snd-switch'),thought('d2',x['locked'],2),wait('d3',1.5),message('d4','stranger',x['stranger'],x['msg3']),wait('d5',4),message('d6','stranger',x['stranger'],x['msg4']),wait('d7',2.5),sound('d8','snd-switch',1),ex.switch('d9',1),wait('d10',1),thought('d11',x['dark'],3),mark('d0'),cmd('d12','saveGame',slotSrc='const',slot=1,name=x['title'],ok=0)])
    fuse=page('fuse-1',[play('f1','break-in'),ex.switch('f2',2),mark('f0')],{'sw1':1})
    closet=page('hide-1',[ex.switch('h0',3),play('h1','hidden'),ex.dialog('h2',x['end']),cmd('h3','fade',dir='out',seconds=1.5,color='#000000'),script('h4','game.ui.quit()')],{'sw1':2})
    caught=page('caught-1',[play('c1','caught'),cmd('c2','actorStat',actor=1,stat='hp',op='sub',n=9999)],None,False); caught['trigger']='signal'; caught['signal']={'name':'caught','var':0}
    free(opening); free(lock)
    objects.extend([event('opening-event',(0,0,8),[opening,done('opening-2')]),event('back-door-event',(-4.5,0,-5.2),[lock,done('door-2')]),event('fuse-event',(-5.3,0,0),[idle('fuse-0'),fuse,done('fuse-2')]),event('wardrobe-event',(4.5,0,-4.4),[idle('hide-0'),closet]),event('caught-event',(0,0,9),[caught])])
    for o,name in zip([o for o in objects if o['type']=='event'],x['names']): o['name']=name
    for name in ['opening-event','caught-event']: next(o for o in objects if o['id']==name)['props']['participantId']='player'
    for name in ['back-door-event','fuse-event','wardrobe-event']: next(o for o in objects if o['id']==name)['props']['reach']=1.6

# --- Sonido original -------------------------------------------------------
def wav(seconds, fn):
    rate=22050; out=io.BytesIO()
    with wave.open(out,'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate)
        w.writeframes(b''.join(struct.pack('<h',int(32000*max(-1,min(1,fn(i/rate))))) for i in range(int(seconds*rate))))
    return out.getvalue()
def audio():
    rnd=random.Random(1140); low=[0.0]
    def noise(k):
        low[0]+=(rnd.uniform(-1,1)-low[0])*k; return low[0]
    s=lambda f,t: math.sin(2*math.pi*f*t)
    env=lambda t,n: min(1,t*4)*min(1,max(0,n-t)*2)
    return {
        'snd-wind':('Wind.wav',wav(5,lambda t: noise(.03)*3*env(t,5)*(.6+.4*s(.4,t)))),
        'snd-hum':('Hum.wav',wav(4,lambda t: (.18*s(55,t)+.07*s(110.7,t))*env(t,4))),
        'snd-switch':('Switch.wav',wav(.25,lambda t: rnd.uniform(-1,1)*math.exp(-t*70)*.8+s(140,t)*math.exp(-t*30)*.5)),
        'snd-creak':('Creak.wav',wav(1.4,lambda t: .35*math.copysign(1,s(90+60*t+25*s(5,t),t))*max(0,s(9+6*t,t))*env(t,1.4))),
        'snd-sting':('Sting.wav',wav(1.8,lambda t: .22*(s(311,t)+s(330,t)+s(466,t)+s(494,t))*math.exp(-t*1.6)+noise(.5)*math.exp(-t*9)*.5)),
        'snd-heart':('Heart.wav',wav(3,lambda t: .9*sum(s(52,t-b)*math.exp(-(t-b)*16) for b in [0,.28,1,1.28,2,2.28] if t>=b))),
        'snd-siren':('Siren.wav',wav(4,lambda t: .25*math.sin(2*math.pi*(760*t-180/(2*math.pi*.5)*math.cos(2*math.pi*.5*t)))*env(t,4))),
    }

def build(lang, final):
    global objects, seq
    x=TEXT[lang]; objects=[]; seq=0
    house(); intruder(); lights(); player(); sources()
    tl=[]; scripts=[{'id':'player-script','name':'Player.js','folder':'Assets/Scripts','execution':'node'}]
    files={'Assets/Scripts/Player.js':(SRC/'Player.js').read_bytes()}
    if final:
        cameras(); events(x); tl=timelines(x)
        next(o for o in objects if o['id']=='house-body')['scriptIds']=['house-script']; next(o for o in objects if o['id']=='intruder')['scriptIds']=['intruder-script']
        scripts+=[{'id':'house-script','name':'House.js','folder':'Assets/Scripts','execution':'node'},{'id':'intruder-script','name':'Intruder.js','folder':'Assets/Scripts','execution':'node'}]
        files['Assets/Scripts/House.js']=(SRC/'House.js').read_text('utf-8').replace('__GOALS__',json.dumps({k:x[k] for k in ['lock','fuse','hide']},ensure_ascii=False)).encode()
        files['Assets/Scripts/Intruder.js']=(SRC/'Intruder.js').read_bytes()
    clips=audio(); gm={'id':'house-manager','name':'House.gamemanager','folder':'Assets/GameManagers','camera':'player-camera','profile':'','rules':{},'presentation':{'hud':'','crosshair':'engine_widget_crosshair','dialogue':'engine_widget_dialogue','interactionPrompt':'engine_widget_interactionPrompt','phone':'engine_widget_phone','gameOver':'engine_widget_gameOver','pauseMenu':''}}
    base=json.loads(zipfile.ZipFile(OUT/f'First-Narrative-1.0.0-{lang.upper()}.lfproj').read('project.json'))
    keep=['format','app','version','runtimeFormat','widgetPresentationVersion','nativePresentationVersion','createdAt','updatedAt','savedAt','settings','template','prefabs','meshes','models','shaders','liquids','vfx','physicsMaterials','blendTrees','materials','profiles','animations','cinematics','captures','game']
    actions=[a for a in base['inputMap']['actions'] if not a['name'].startswith('tutorial_')]+[{'name':'ui_phone','bindings':['Tab'],'deadzone':.25}]
    names=['Power cut','Intruder inside','Hidden'] if final else []
    meta={**{k:base[k] for k in keep if k in base},'id':f'century-docs-midnight-{lang}'+('' if final else '-start'),'name':x['title'],
        'scenes':[{'id':SCENE,'name':'House','folder':'Assets/Scenes','count':len(objects),'worldSettings':{'gameManagerId':gm['id']},'transitions':{**base['scenes'][0]['transitions'],'enter':True,'inSeconds':.6,'delay':1}}],'activeSceneId':SCENE,
        'folders':['Assets','Assets/Scenes','Assets/GameManagers','Assets/UI','Assets/Scripts','Assets/Audio','Assets/Timelines'],
        'assets':[{'id':i,'name':n,'folder':'Assets/Audio','kind':'audio','ext':'wav'} for i,(n,_) in clips.items()],'scripts':scripts,
        'render':base['render'],'gameManagers':[gm],'inputMap':{'actions':actions},'timelines':tl,'uis':[{'id':'goal-hud','name':'Goal.widget','folder':'Assets/UI'}],
        'database':{'switches':names,'variables':[],'actors':[{'id':1,'name':x['actor']}],'system':{'party':[{'actor':1}],'allowTimelineSkip':True}}}
    env=json.loads(zipfile.ZipFile(OUT/f'First-Narrative-1.0.0-{lang.upper()}.lfproj').read('Assets/Scenes/Room.scene.json'))
    env['environment']['level']['name']=x['title']
    hud=ex.widget({'note':'','controls':x['controls']})
    hud['widgets'][0]['children'][0]['slot']['offsets']=[28,64,720,44]
    files.update({'project.json':ex.encode(meta),'Assets/Scenes/House.scene.json':ex.encode({'objects':objects,'environment':env['environment'],'terrain':env['terrain'],'signalConnections':[]}),'Assets/GameManagers/House.gamemanager':ex.encode(gm),'Assets/UI/Goal.widget':ex.encode(hud),**{'Assets/Audio/'+n:d for n,d in clips.values()}})
    dest=OUT/f"Alone-Until-Midnight-{'' if final else 'Start-'}1.0.0-{lang.upper()}.lfproj"
    with zipfile.ZipFile(dest,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for name,value in sorted(files.items()):
            info=zipfile.ZipInfo(name,(2026,12,27,0,0,0)); info.compress_type=zipfile.ZIP_DEFLATED; info.external_attr=0o100644<<16; z.writestr(info,value)
    print(dest.name,len(objects),'nodes',dest.stat().st_size//1024,'KB')
if __name__=='__main__':
    for lang in TEXT:
        for final in (False,True): build(lang,final)
