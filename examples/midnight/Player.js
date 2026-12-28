// @author: ArielByx
// Fecha: 27/12/2026
// Descripcion del archivo: Movimiento, mirada, interacción y móvil del jugador en primera persona.
let view, interaction, live = false, locked = false;

function _ready() {
  view = node.children.find(child => child.type === 'camera');
  interaction = game.interaction.open({ actor: node, view, actorId: 0, presentation: true, radius: 0.32, height: 1.8 });
  live = true;
}
function ownsView() {
  const camera = game.camera.active;
  return live && camera?.kind === 'camera3d' && camera.id === view.id && !game.phone.isOpen;
}
function _process() {
  if (!live) return;
  if (game.input.justPressed('ui_phone')) game.phone.isOpen ? game.phone.close() : void game.messages.open('mum');
  const owns = ownsView() && game.input.controlMode === 'free';
  if (owns !== locked) { game.input.setPointerLock(owns); locked = owns; }
  if (!owns) return;
  const { x, y } = game.input.pointerDelta;
  if (x || y) {
    const [a, b, c] = node.rotation, [p, q, r] = view.rotation;
    node.rotation = [a, b - x * 0.12, c];
    view.rotation = [Math.max(-80, Math.min(80, p - y * 0.12)), q, r];
    game.node('flashlight').rotation = [view.rotation[0], 0, 0];
  }
  if (game.input.justPressed('interact')) interaction.interact();
}
function _physics_process() {
  if (!live) return;
  const fall = node.velocity[1];
  if (!ownsView() || game.input.controlMode !== 'free') { node.velocity = [0, fall, 0]; return; }
  const move = game.input.vector('move_left', 'move_right', 'move_back', 'move_forward');
  const [x, , z] = node.worldForward, length = Math.hypot(x, z) || 1, fx = x / length, fz = z / length;
  node.velocity = [2.7 * (fx * move.y - fz * move.x), fall, 2.7 * (fz * move.y + fx * move.x)];
}
function _exit_tree() {
  live = false;
  if (locked) game.input.setPointerLock(false);
  interaction?.close();
}
