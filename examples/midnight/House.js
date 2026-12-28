// @author: ArielByx
// Fecha: 27/12/2026
// Descripcion del archivo: Luces, puerta trasera y objetivo según los interruptores de la partida.
const goals = __GOALS__;
const houseLights = ['living-light', 'kitchen-light', 'bedroom-light', 'hall-light'];
let last = '';

function goal() {
  if (game.switch('Hidden')) return '';
  if (game.switch('Intruder inside')) return goals.hide;
  if (game.switch('Power cut')) return goals.fuse;
  return goals.lock;
}
function _process() {
  const cut = game.switch('Power cut'), inside = game.switch('Intruder inside'), hidden = game.switch('Hidden');
  const state = [cut, inside, hidden].join();
  if (state === last) return;
  last = state;
  for (const name of houseLights) game.node(name).light.on = !cut || (inside && name === 'hall-light');
  game.node('flashlight').light.on = cut && !hidden;
  game.node('back-door').rotation = [0, inside ? -100 : 0, 0];
  game.emit('tutorial.status', goal());
}
