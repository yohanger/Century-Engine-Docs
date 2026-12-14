// @author: ArielByx
// Fecha: 13/12/2026
// Descripcion del archivo: Controlador didáctico original y reconciliación de estado de la sala narrativa.
const messages = __MESSAGES__;
let view, interaction;
let live = false, pending = false, lockedPointer = false;
let lastStatus = '', lastDoor = null, lastKey = null;

function _ready() {
  view = node.children.find(child => child.type === 'camera');
  if (!view) throw new Error('Narrative: camera missing');
  interaction = game.interaction.open({actor:node,view,actorId:0,presentation:true,radius:0.32,height:1.8});
  live = true;
}
function ownsView() {
  const camera = game.camera.active;
  return live && view.is_valid() && camera?.kind === 'camera3d' && camera.id === view.id;
}
function status() {
  if (game.switch(3)) return messages.done;
  if (game.switch(2)) return messages.exit;
  if (game.party.has('items',1)) return messages.door;
  if (game.switch(1)) return messages.key;
  return messages.note;
}
function reconcile() {
  const open = game.switch(2);
  const collected = game.selfSwitch('A', 'key-event');
  // El estado lógico es autoridad. La animación previa es solo presentación.
  if (lastDoor !== open) {
    const panel = game.node('door-panel'), shape = game.node('door-shape');
    if (!panel || !shape) throw new Error('Narrative: door references missing');
    panel.position = [0,open ? 3.85 : 1.05,0];
    shape.disabled = open;
    lastDoor = open;
  }
  if (lastKey !== collected) {
    const key = game.node('key-mesh');
    if (!key) throw new Error('Narrative: key reference missing');
    key.visible = !collected;
    lastKey = collected;
  }
  const next = status();
  if (lastStatus !== next) {
    lastStatus = next;
    game.emit('tutorial.status', next).catch(error => {
      if (live) { lastStatus = ''; console.error(error); }
    });
  }
}
async function checkpoint(load) {
  if (pending || game.save.busy) return;
  pending = true;
  try {
    const ok = load ? await game.save.load(1) : await game.save.save(1,{name:'Narrative'});
    if (!live) return;
    if (load && ok) { lastDoor = null; lastKey = null; lastStatus = ''; }
    game.log(ok ? (load ? messages.loaded : messages.saved) : messages.noSave);
  } catch(error) { if (live) console.error(error); }
  finally { pending = false; }
}
function _process() {
  if (!live) return;
  reconcile();
  const owns = ownsView();
  if (owns !== lockedPointer) { game.input.setPointerLock(owns); lockedPointer = owns; }
  if (!owns || ['frozen','face'].includes(game.input.controlMode)) return;
  const {x,y} = game.input.pointerDelta;
  if (x || y) {
    const [a,b,c] = node.rotation;
    node.rotation = [a,b-x*0.12,c];
    const [p,q,r] = view.rotation;
    view.rotation = [Math.max(-80,Math.min(80,p-y*0.12)),q,r];
  }
  if (game.input.controlMode !== 'free' || pending) return;
  if (game.input.justPressed('interact')) interaction.interact();
  else if (game.input.justPressed('tutorial_save')) void checkpoint(false);
  else if (game.input.justPressed('tutorial_load')) void checkpoint(true);
}
function _physics_process() {
  if (!live) return;
  const velocity = node.velocity;
  if (!ownsView() || game.input.controlMode !== 'free' || pending) {
    node.velocity = [0,velocity[1],0];
    return;
  }
  const input = game.input.vector('move_left','move_right','move_back','move_forward');
  const forward = node.worldForward;
  const length = Math.hypot(forward[0],forward[2]) || 1;
  const fx = forward[0]/length, fz = forward[2]/length;
  node.velocity = [2.7*(fx*input.y-fz*input.x),velocity[1],2.7*(fz*input.y+fx*input.x)];
}
function _exit_tree() {
  live = false;
  if (lockedPointer) game.input.setPointerLock(false);
  interaction?.close();
  lockedPointer = false;
}
