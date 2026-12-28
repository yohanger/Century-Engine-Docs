// @author: ArielByx
// Fecha: 27/12/2026
// Descripcion del archivo: Persecución por habitaciones, captura y balanceo de las piernas del intruso.
const speed = 1.9, reach = 0.9;
const doors = { kitchen: [-3, -1], bedroom: [3, -1], living: [0, 1] };
let caught = false, stride = 0, before = null;

const room = ([x, , z]) => z > 1 ? 'living' : z < -1 ? (x < 0 ? 'kitchen' : 'bedroom') : 'hall';

// Siguiente punto: directo si comparten habitación; si no, por la puerta que toca.
function next(from, to) {
  const a = room(from), b = room(to);
  if (a === b) return [to[0], to[2]];
  const [x, z] = doors[a === 'hall' ? b : a], side = Math.sign(z);
  if (a === 'hall') return Math.abs(from[0] - x) > 0.2 ? [x, 0] : [x, z + side * 0.6];
  return Math.abs(from[0] - x) > 0.2 ? [x, z + side * 0.6] : [x, 0];
}
function swing(delta) {
  const [x, , z] = node.worldPosition;
  const moved = before ? Math.hypot(x - before[0], z - before[1]) : 0;
  before = [x, z];
  stride += moved * 5;
  const angle = moved > 0.0005 && moved < 0.5 ? Math.sin(stride) * 28 : 0;
  game.node('intruder-leg-left').rotation = [angle, 0, 0];
  game.node('intruder-leg-right').rotation = [-angle, 0, 0];
}
function _process(delta) {
  swing(delta);
  if (!game.switch('Intruder inside')) { caught = false; return; }
  if (caught || game.switch('Hidden') || game.input.controlMode !== 'free') return;
  const player = game.node('Player').worldPosition, here = node.position;
  if (Math.hypot(player[0] - here[0], player[2] - here[2]) < reach) {
    caught = true;
    game.emit('caught');
    return;
  }
  const [x, z] = next(here, player);
  const dx = x - here[0], dz = z - here[2], length = Math.hypot(dx, dz) || 1;
  const step = Math.min(length, speed * delta);
  node.position = [here[0] + dx / length * step, here[1], here[2] + dz / length * step];
  node.rotation = [0, Math.atan2(-dx, -dz) * 180 / Math.PI, 0];
}
