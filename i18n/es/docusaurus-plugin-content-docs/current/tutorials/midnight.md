---
title: "Paso a paso: un corto de terror con cinemáticas"
sidebar_position: 2
---

Vas a construir «Solo hasta medianoche», un juego corto de terror en primera persona. Estás solo en casa de noche, tu madre te escribe al móvil, alguien más también, se va la luz y entra un intruso. Si te atrapa, pierdes. Si te escondes a tiempo, sobrevives.

El estilo es el de los cortos de terror doméstico con mensajes de móvil. La historia, la casa, los textos y los sonidos son originales y puedes reutilizarlos.

![Cinemática: el intruso entra por la puerta de la cocina.](/img/midnight-break-in-es.png)

**Descargas**

- [Proyecto inicial](pathname:///downloads/Alone-Until-Midnight-Start-1.0.0-ES.lfproj): la casa, las luces, los sonidos, el jugador y la figura del intruso. No tiene cámaras de cine, eventos ni reglas. Síguelo con este.
- [Proyecto terminado](pathname:///downloads/Alone-Until-Midnight-1.0.0-ES.lfproj): el resultado, para comparar cuando algo no te cuadre.

**Lo que aprenderás**

| Paso | Construyes | Usas |
|---|---|---|
| 1–2 | El estado de la partida | Base de datos |
| 3–4 | Una apertura con tres cámaras | Camera3D y Línea de tiempo |
| 5 | El arranque y los mensajes | Eventos y móvil |
| 6–7 | La puerta y el apagón | Script de Nodo y guardado |
| 8 | La entrada del intruso | Cuatro cámaras y animación de nodos |
| 9–10 | La persecución y la derrota | Script, señal y Game Over |
| 11 | El escondite y el final | Tres cámaras y luces animadas |

Respeta los nombres escritos en `código`: los scripts buscan los nodos y los interruptores por ese nombre.

## Paso 1. Abre la casa y camina

1. En el Hub elige **Añadir > Importar proyecto…** y selecciona el `.lfproj` descargado. No uses **Importar carpeta…**: solo admite una carpeta que ya contenga un `project.lfproj`.
2. El proyecto aparece con el texto **Sin carpeta asociada**, que es normal. Selecciónalo y pulsa **Abrir editor**.
3. El sistema te pide una carpeta. Elige cualquiera, por ejemplo la de tus juegos: el editor crea dentro una subcarpeta, guarda ahí el proyecto y lo abre.
4. Pulsa **F5**. Te mueves con WASD y miras con el ratón. Haz clic en la vista del juego si el ratón no responde.
5. Recorre la casa y pulsa **F5** otra vez para salir.

![La casa vista desde arriba: cocina, dormitorio, pasillo y salón.](/img/midnight-house-es.png)

Al fondo a la izquierda está la cocina, con la puerta trasera. Al fondo a la derecha, el dormitorio con el armario. El pasillo cruza la casa y termina al oeste en la caja de plomos. Tú empiezas en el salón. En la imagen el techo está oculto; en el proyecto lo verás puesto.

**Comprueba:** puedes ir del salón a la cocina y al dormitorio sin atravesar paredes.

## Paso 2. Crea los tres interruptores

La partida solo necesita recordar tres hechos.

1. Abre la **Base de datos** y entra en **Interruptores y variables**.
2. Escribe `Power cut` en 0001, `Intruder inside` en 0002 y `Hidden` en 0003.
3. Pulsa **Aceptar**.

![Los tres interruptores en la base de datos.](/img/midnight-switches-es.png)

**Comprueba:** al reabrir la ventana, los tres nombres siguen en ese orden.

## Paso 3. Coloca las cámaras

Una cinemática con varias cámaras es una lista de cortes entre nodos Camera3D. Primero se colocan las cámaras y después se decide cuándo entra cada una.

1. Haz clic en un hueco vacío para no tener nada seleccionado.
2. Abre **Crear**, busca `camera`, elige **Cámara** y pulsa **Crear**.
3. En el Inspector cambia el **nombre**, la posición y la rotación en **Transformación**, el **FOV °** y pon **Eje del FOV** en **Horizontal**. Deja **Cámara principal** desmarcada.
4. Repite con cada fila.

| Nombre | Posición | Rotación | FOV | Padre |
|---|---|---|---|---|
| `cam-street` | -5, 1.4, 15.2 | 0.5, -26.11, 0 | 60 | |
| `cam-hall` | 5.4, 1.9, 0.3 | -3.51, 88.49, 0 | 70 | |
| `cam-living` | -1.4, 1.5, 2 | -8.9, -120.58, 0 | 65 | |
| `cam-fuse` | -4.9, 1.55, 0.35 | -7, 70.71, 0 | 55 | |
| `cam-yard` | -7.2, 1.7, -11.6 | -4.57, -153.43, 0 | 60 | |
| `cam-kitchen` | -1.3, 1.7, -1.6 | -6.23, 36.87, 0 | 65 | |
| `cam-mask` | 0.05, 1.6, -0.95 | 1.2, 176.99, 0 | 50 | `Intruder` |
| `cam-low` | 0.3, 0.75, -1.15 | 32.25, 165.38, 0 | 65 | `Intruder` |
| `cam-wardrobe` | 5.5, 1.5, -4.4 | -6.68, 121.83, 0 | 70 | |
| `cam-corner` | 0.4, 2.4, -1.4 | -14.3, -56.89, 0 | 75 | |
| `cam-end` | -7, 2.6, 18 | -4.5, -31.61, 0 | 60 | |

`cam-mask` y `cam-low` son hijas de `Intruder`: arrástralas sobre él en el árbol de la escena **antes** de escribir su posición, porque esos valores son relativos al padre. Así lo siguen a donde vaya y siempre lo tienen en cuadro.

![Una cámara seleccionada, con su encuadre en la vista previa.](/img/midnight-camera-es.png)

**Comprueba:** al seleccionar `cam-kitchen`, la vista previa enseña la puerta trasera. Puedes ajustar cualquier encuadre a tu gusto.

## Paso 4. Monta la apertura con tres cámaras

### Los cortes

1. Abre **Ventana > Línea de tiempo**. Sin nada seleccionado, pulsa **Crear** y llámala `Opening`.
2. En el Inspector pon **Duration (s)** en 12 y **Barras de cine (%)** en 12. Deja marcada **Block Gameplay Input**: bloquea al jugador durante la escena.
3. Haz clic derecho en la zona de pistas y elige **Añadir plano de cámara > cam-street**.
4. Selecciona el plano y escribe en el Inspector **Inicio (s)** 0 y **Duración (s)** 4.5.
5. Añade los otros dos desde la misma pista, uno detrás de otro.

| Plano | Inicio | Duración |
|---|---|---|
| `cam-street` | 0 | 4.5 |
| `cam-hall` | 4.5 | 3.5 |
| `cam-living` | 8 | 4 |

![El menú para añadir un plano con cualquiera de las cámaras.](/img/midnight-add-shot-es.png)

Si un plano empieza justo donde acaba el anterior, el cambio es un corte seco. Si se solapan, se mezclan.

### El movimiento de cámara

Cada cámara es un nodo, así que se anima como cualquier otro.

1. Selecciona `cam-street` en la escena.
2. Haz clic derecho en la zona de pistas y elige **Añadir pista > Nodo**. Aparece su pista **Posición**.
3. Haz clic derecho en esa pista, elige **Añadir clave aquí** y escribe el tiempo y la posición en el Inspector.
4. Las claves nuevas ya van con Ease In Out **hasta la siguiente**: la cámara arranca y frena con suavidad.

| Cámara | Primera clave | Última clave |
|---|---|---|
| `cam-street` | 0 s: -5, 1.4, 15.2 | 4.5 s: -2.4, 1.4, 13.6 |
| `cam-hall` | 4.5 s: 5.4, 1.9, 0.3 | 8 s: 3.6, 1.9, 0.3 |
| `cam-living` | 8 s: -1.4, 1.5, 2 | 12 s: -0.5, 1.4, 2.5 |

### Subtítulos y sonido

1. **Añadir pista > Comandos**. En ella, **Añadir clave aquí** y pulsa **Editar comandos…** en el Inspector.
2. Inserta **Subtítulo** con su texto y sus segundos, y desmarca la espera para que la escena no se detenga.
3. Para el sonido, **Añadir pista > Audio > Wind** en el segundo 0 y **Hum** en el 4.5.

| Tiempo | Subtítulo | Segundos |
|---|---|---|
| 0.8 | Viernes, 23:40. | 3 |
| 4.8 | Tus padres no vuelven hasta medianoche. | 2.8 |
| 8.6 | Estás solo en casa. | 2.8 |

![La apertura terminada: planos, movimiento, subtítulos y sonido.](/img/midnight-timeline-es.png)

**Comprueba:** activa **Preview** y pulsa reproducir. Verás los tres cortes con su movimiento.

![El primer plano de la apertura, visto en Play.](/img/midnight-opening-es.png)

## Paso 5. Arranca la escena y manda los mensajes

1. Abre **Crear**, busca `event`, crea un **Event** y llámalo `Apertura`. Colócalo en 0, 0, 8.
2. En el Inspector, asigna **Participante** a `Player`. Un evento que arranca solo necesita saber a quién afecta; sin esto no se ejecuta.
3. Pulsa **Editar páginas y comandos…** y pon el **Disparador** en **Ejecución automática**. En las opciones, pon **Entrada durante el evento** en **Libre**: el jugador puede caminar mientras llegan los mensajes. La línea de tiempo bloquea los controles por su cuenta.
4. Inserta estos comandos con **Insertar comando…**:

| Nº | Comando | Valores |
|---|---|---|
| 1 | Fundido de pantalla | A negro, 0 s |
| 2 | Fundido de pantalla | Desde negro, 1.5 s |
| 3 | Reproducir timeline (cinemática) | `Opening`, esperar |
| 4 | Esperar | 1 s |
| 5 | Script (JavaScript) | Primer mensaje |
| 6 | Esperar | 3 s |
| 7 | Script (JavaScript) | Segundo mensaje |
| 8 | Auto-interruptor | A = ON |

Los dos mensajes llegan al móvil con una línea cada uno:

```js
game.messages.send('mum', 'Salimos ya del restaurante. ¿Has cerrado la puerta de atrás?', { name: 'Mamá' })
```

```js
game.messages.send('mum', 'Compruébalo, por favor. La de la cocina.', { name: 'Mamá' })
```

5. Pulsa **+** para añadir la página 2. Marca la condición **Auto-interruptor A**, pon el disparador en **Al recibir señal** y déjala sin comandos. Es la página de «ya ha pasado».
6. Pulsa **Aceptar**.

En una página automática, el auto-interruptor va siempre el último: cambia de página y cancela lo que quede detrás.

![El móvil con los mensajes, abierto con Tab.](/img/midnight-phone-es.png)

**Comprueba:** pulsa F5. Tras la apertura llegan dos avisos y con **Tab** se abre la conversación. También puedes pulsar **Omitir** durante la escena.

## Paso 6. Haz que la casa reaccione

Un único script aplica los interruptores a la casa: luces, linterna, puerta y objetivo. Como lee el estado, también queda bien al cargar una partida.

1. En **Proyecto**, haz clic derecho en la carpeta `Scripts`, crea un **Script de Nodo (.js)** y llámalo `House.js`.
2. Pega este código y guarda.
3. Selecciona el nodo `House` que contiene las paredes, no la raíz de la escena del mismo nombre, y añádelo en **Scripts de Nodo > Agregar script**.

```js title="House.js"
const goals = {"lock": "Cierra la puerta trasera, en la cocina.", "fuse": "Sube los plomos, al fondo oeste del pasillo.", "hide": "ESCÓNDETE. Armario, dormitorio."};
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
```

**Comprueba:** en Play aparece el objetivo «Cierra la puerta trasera, en la cocina.» y la linterna está apagada.

## Paso 7. La puerta, el extraño y el apagón

1. Crea un **Event** llamado `Cerrar la puerta` en -4.5, 0, -5.2. El nombre se lee en pantalla junto a la tecla E.
2. Ábrelo, pon **Alcance de acción** en 1.6, deja el disparador en **Botón de acción** y pon **Entrada durante el evento** en **Libre**.
3. Inserta los comandos:

| Nº | Comando | Valores |
|---|---|---|
| 1 | Reproducir sonido | `Switch.wav` |
| 2 | Mostrar texto | Cerrada. (Pensamiento, 2 s) |
| 3 | Esperar | 1.5 s |
| 4 | Script (JavaScript) | Mensaje 1 del extraño |
| 5 | Esperar | 4 s |
| 6 | Script (JavaScript) | Mensaje 2 del extraño |
| 7 | Esperar | 2.5 s |
| 8 | Reproducir sonido | `Switch.wav` |
| 9 | Interruptor | `Power cut` = ON |
| 10 | Esperar | 1 s |
| 11 | Mostrar texto | Se ha ido la luz. (Pensamiento, 3 s) |
| 12 | Auto-interruptor | A = ON |
| 13 | Guardar partida | Ranura fija 1 |

```js
game.messages.send('stranger', 'Te he visto cerrarla.', { name: 'Número desconocido' })
```

```js
game.messages.send('stranger', 'Tendrías que haber mirado fuera antes.', { name: 'Número desconocido' })
```

4. Añade la página 2 vacía con la condición **Auto-interruptor A**, igual que en el paso 5.

En cada **Mostrar texto**, elige **Dialogue** en el campo **Widget**. Si lo dejas en «Ninguno», el evento se detiene con un error al llegar al texto.

En estos dos textos, pon **Mientras se muestra** en **Pensamiento: el jugador sigue moviéndose** y escribe los segundos en **Duración (s)**. Un pensamiento se quita solo y no detiene al jugador. Deja **Diálogo** cuando quieras que se pare y pulse una tecla, como en el final.

El guardado del final es el punto de regreso: si pierdes, vuelves aquí y no al principio.

![Los trece comandos de la puerta.](/img/midnight-event-door-es.png)

**Comprueba:** al cerrar la puerta llegan los dos mensajes, se apaga la casa, se enciende la linterna y el objetivo cambia.

![El pasillo a oscuras, con la linterna sobre la caja de plomos.](/img/midnight-dark-es.png)

## Paso 8. La entrada del intruso, con cuatro cámaras

Crea otra línea de tiempo, `Break in`, de 10 segundos y con barras de cine del 12 %.

| Plano | Inicio | Duración | Qué cuenta |
|---|---|---|---|
| `cam-fuse` | 0 | 1.6 | La caja de plomos, de cerca |
| `cam-yard` | 1.6 | 2.8 | Alguien camina hacia la puerta |
| `cam-kitchen` | 4.4 | 3.6 | La puerta se abre y entra |
| `cam-mask` | 8 | 2 | Su cara |

Ahora mueve al intruso y la puerta. Añade una pista de Nodo para `Intruder` y otra para `back-door`; en esta, cambia **Propiedad** a **Rotación (°)**. Para el intruso, pon **Hasta la siguiente** en Linear.

| Nodo | Claves |
|---|---|
| `Intruder`, posición | 0 s y 1.6 s: -4.5, 0, -9 · 3.8 s y 5.8 s: -4.5, 0, -6.7 · 7.8 s y 10 s: -4.5, 0, -4.8 |
| `Intruder`, rotación | 0 s y 10 s: 0, 180, 0 |
| `back-door`, rotación | 0 s y 4.8 s: 0, 0, 0 · 6 s: 0, -100, 0 |

Dos claves seguidas con el mismo valor son una pausa: el intruso se para ante la puerta mientras se abre.

| Tiempo | Pista | Contenido |
|---|---|---|
| 0.4 | Audio | `Switch` |
| 1.8 | Audio | `Wind` |
| 2 | Comandos | Subtítulo: La cerradura. Alguien está girando la cerradura. (2.2 s) |
| 4.6 | Audio | `Creak` |
| 8 | Audio | `Sting` |
| 8.2 | Comandos | Subtítulo: Escóndete. (1.6 s) |

![Break in: cuatro planos sobre el movimiento del intruso y de la puerta.](/img/midnight-timeline-break-in-es.png)

Lánzala desde la caja de plomos:

1. Crea un **Event** llamado `Caja de plomos` en -5.3, 0, 0, con alcance 1.6.
2. Página 1: disparador **Al recibir señal**, sin comandos. Hasta el apagón no se puede usar.
3. Página 2: condición **Interruptor** `Power cut`, disparador **Botón de acción** y tres comandos: **Reproducir timeline** `Break in` con espera, **Interruptor** `Intruder inside` = ON y **Auto-interruptor** A = ON.
4. Página 3: condición **Auto-interruptor A**, disparador **Al recibir señal**, sin comandos.

![La página 2 de la caja de plomos, activa solo con el apagón.](/img/midnight-event-fuse-es.png)

Gana la última página cuyas condiciones se cumplen. Por eso van en ese orden: antes, durante y después.

**Comprueba:** sin apagón la caja no ofrece nada. Con apagón, E lanza la escena y al volver el objetivo es esconderse.

## Paso 9. La persecución

1. Crea el script de nodo `Intruder.js` y pega el código.
2. Añádelo al nodo `Intruder`.

```js title="Intruder.js"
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
```

El intruso va de habitación en habitación por las puertas. Camina a 1.9 metros por segundo y tú a 2.7: puedes escapar si no te paras. Cuando está a menos de 0.9 metros, emite la señal `caught` y deja de perseguir.

**Comprueba:** tras la cinemática, camina hacia ti. Todavía no pasa nada cuando te alcanza.

## Paso 10. Que te atrape y pierdas

1. Crea la línea de tiempo `Caught`, de 3.6 segundos, con barras del 12 %.
2. Añade los planos `cam-low` (inicio 0, duración 1.1) y `cam-mask` (inicio 1.1, duración 2.5).
3. Añade los audios `Sting` en 0 y `Heart` en 1.1.
4. Crea un **Event** llamado `Atrapado` en 0, 0, 9 y asigna **Participante** a `Player`.
5. En su página, pon el disparador en **Al recibir señal** y escribe `caught` como señal personalizada.
6. Inserta **Reproducir timeline** `Caught` con espera y **Cambiar vida / energía**: actor 1, vida, restar 9999.

![El evento que escucha la señal y quita la vida.](/img/midnight-event-caught-es.png)

No hace falta programar la derrota. Cuando todo el grupo se queda sin vida, el motor abre el Game Over. En el proyecto inicial ya está elegido en `House.gamemanager`, en la presentación de Game Over; en un proyecto tuyo tendrás que asignarlo ahí.

![Primer plano del intruso al atraparte.](/img/midnight-caught-es.png)

![La pantalla de derrota con Continuar y Terminar.](/img/midnight-game-over-es.png)

**Comprueba:** déjate atrapar. **Continuar** te devuelve al apagón, con la casa a oscuras y el intruso fuera.

## Paso 11. Escóndete y sobrevive

Crea la línea de tiempo `Hidden`, de 17 segundos y barras del 12 %.

| Plano | Inicio | Duración | Qué cuenta |
|---|---|---|---|
| `cam-wardrobe` | 0 | 8 | Lo ves acercarse entre los listones |
| `cam-corner` | 8 | 4.6 | Mira el armario y se marcha |
| `cam-end` | 12.6 | 4.4 | La calle y las sirenas |

| Nodo | Claves |
|---|---|
| `Intruder`, posición | 0 s: 3, 0, 0 · 2.6 s: 3, 0, -2.2 · 5 s y 9.4 s: 4.1, 0, -4 · 12.4 s: 3, 0, -1.4 · 17 s: 3, 0, 0 |
| `Intruder`, rotación | 0 s y 2.6 s: 0, 0, 0 · 3.2 s y 5 s: 0, -32, 0 · 5.8 s y 9 s: 0, -90, 0 · 9.6 s y 17 s: 0, -203, 0 |
| `cam-end`, posición | 12.6 s: -7, 2.6, 18 · 17 s: -5, 2.6, 17 |

Para las sirenas, anima la energía de las luces `police-red` y `police-blue`: alterna 0 y 3 cada 0.35 segundos desde el segundo 8.6, una al revés que la otra, con interpolación de corte.

| Tiempo | Pista | Contenido |
|---|---|---|
| 0, 3 y 6 | Audio | `Heart` |
| 0.5 | Comandos | Subtítulo: No respires. (2.4 s) |
| 5.2 | Comandos | Subtítulo: Está justo ahí. (2.4 s) |
| 8.6 y 12.6 | Audio | `Siren` |
| 13 | Comandos | Subtítulo: Las sirenas llegaron a las 23:58. (3.4 s) |

Y el evento del armario:

1. Crea un **Event** llamado `Esconderse` en 4.5, 0, -4.4, con alcance 1.6.
2. Página 1: disparador **Al recibir señal**, sin comandos.
3. Página 2: condición **Interruptor** `Intruder inside`, disparador **Botón de acción** y estos comandos:

| Nº | Comando | Valores |
|---|---|---|
| 1 | Interruptor | `Hidden` = ON |
| 2 | Reproducir timeline (cinemática) | `Hidden`, esperar |
| 3 | Mostrar texto | Has sobrevivido a la noche. Fin del tutorial. (Widget: Dialogue) |
| 4 | Fundido de pantalla | A negro, 1.5 s |
| 5 | Script (JavaScript) | `game.ui.quit()` |

`Hidden` se activa primero para que la persecución se detenga antes de que empiece la escena.

![El intruso visto desde dentro del armario.](/img/midnight-hidden-es.png)

**Comprueba:** llega al armario antes que él y pulsa E. En el texto final, la primera E completa la frase y la segunda la cierra; la pantalla funde a negro y Play termina.

## Paso 12. Juega los dos finales

Guarda el proyecto y recorre esta lista de una vez:

- [ ] La apertura tiene tres cortes y se puede omitir.
- [ ] La puerta apaga la casa y guarda la partida.
- [ ] La caja de plomos lanza la entrada del intruso.
- [ ] Si te quedas quieto, te atrapa y aparece el Game Over.
- [ ] **Continuar** vuelve al apagón.
- [ ] Si corres al armario, ves el final.

Si algo falla, abre la **Consola**:

| Lo que ves | Causa habitual |
|---|---|
| «no triggering participant or assigned CharacterBody3D» | Falta el **Participante** en `Apertura` o `Atrapado` |
| «el rol dialogue requiere un recurso de presentación» | Falta elegir **Dialogue** en un **Mostrar texto** |
| La pantalla se queda en negro al empezar | El auto-interruptor de `Apertura` no es el último comando |
| El intruso no te sigue | El script no está en `Intruder` o un interruptor tiene otro nombre |
| Muere el jugador y no sale nada | Falta el Game Over en el GameManager |

## Hazlo tuyo

- Cambia `speed` en `Intruder.js`: 1.6 es indulgente y 2.4, cruel.
- Sustituye la figura de cubos por un modelo animado, como hijo de `Intruder`.
- Añade mensajes con respuesta. Mira [móvil y PC](../systems/devices.md).
- Añade otra habitación y su puerta a la tabla `doors`.

El proyecto terminado se ha jugado en el modo Play del editor en los dos idiomas, con derrota, **Continuar** y final. El juego exportado no se ha probado; antes de publicarlo sigue [exportación del juego](../distribution/game.md) y [prueba tu juego](validation.md).
