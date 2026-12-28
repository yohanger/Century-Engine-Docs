---
title: "Móvil y PC del juego"
sidebar_position: 17
---

Century incluye un móvil y un PC ficticios que el jugador puede usar dentro del juego. Su contenido se controla con JavaScript o con nodos Blueprint, y viaja en la partida guardada.

## Móvil

El móvil entra por la derecha de la pantalla. En un proyecto nuevo se abre con **Tab** (acción `ui_phone` del Input Map): abre el chat que se está notificando o, si no hay ninguno, la pantalla de inicio. Un proyecto anterior conserva su configuración: asigna el widget al rol `phone` del GameManager y la tecla en Input Map.

![El móvil sobre el ejemplo en marcha, con dos mensajes sin leer.](/img/game-phone-es.png)

```js
game.messages.send('ana', '¿Llegaste bien?', { name: 'Ana' })
game.messages.send('ana', 'Mira esto', { image: 'playa.jpg' })
game.messages.typing('ana')

game.phone.app('camara', { name: 'Cámara', widget: 'Camara', color: '#8e8e93' })
game.phone.open('camara')
```

Si el jugador no está leyendo ese chat, el mensaje muestra una notificación. Con `key` en lugar de texto se usa Localization, y el historial cambia con el idioma del juego; lo que escribe el jugador no se traduce.

El widget de una app se diseña a **375 × 667** y sus primeros 20 px son de la barra de estado. Caben 24 apps en el inicio y 4 en el dock. Una app sin widget solo emite la señal `phoneApp`.

## PC

**Juego → Añadir PC a la escena** crea un monitor completo. Si hay un modelo seleccionado, añade solo la pantalla a ese modelo. También puedes partir del prefab nativo del PC y sustituir el contenido de su nodo «Modelo».

El escritorio mide 1024 × 768 y admite cuatro ventanas; la quinta cierra la del fondo. Todas las pantallas de la escena muestran el mismo PC. Al usarlo, la cámara se acerca y el ratón queda libre; se sale con `Esc` o con «Apagar equipo».

![El PC en uso durante la partida, con el Buscaminas abierto.](/img/game-pc-es.png)

```js
game.pc.app('notas', { name: 'Notas', widget: 'Notas', width: 480, height: 360 })
game.pc.files.add('Documentos/clave.txt', { text: 'La clave es 1987' })
await game.pc.use()          // continúa cuando el jugador se levanta
```

| Programa incluido | Uso |
| --- | --- |
| Mensajes | Los mismos chats del móvil. |
| Explorador y Papelera | Carpetas Documentos, Imagenes y Videos; textos, imágenes y vídeos. |
| Truitch | Directos ficticios con vídeo y chat. No se conecta a internet. |
| Buscaminas | Partida propia; es lo único que no se guarda. |

```js
game.truitch.live({ channel: 'marta_dev', title: 'Mi primer juego', video: 'directo.mp4', viewers: 1284 })
game.truitch.chat('pixel_ana', '¡Hola a todos!', { badge: 'sub' })
game.truitch.open({ max: true })
```

Un vídeo en una pantalla del mundo cuesta rendimiento. Usa vídeos de resolución moderada y mide en tu equipo de destino.

## Señales

| Señal | Cuándo se emite |
| --- | --- |
| `chatMessage`, `chatOpened` | El jugador responde en un chat, o abre uno. |
| `phoneApp`, `pcApp` | Uso de una app del móvil o de un programa del PC. |
| `pcFile` | Archivo abierto, eliminado o restaurado, o papelera vaciada. |
| `pcGame` | Buscaminas. |
| `truitchMessage`, `truitchFollow`, `truitchEnded` | Mensaje del jugador, botón de seguir y final del vídeo. |

Escúchalas con `game.on(nombre, fn)` o con los nodos de señal de Blueprint. Las operaciones están en las categorías Messages, Phone, PC y Truitch de la [referencia Blueprint](../reference/blueprint/index.md).

Referencias: [MessagesApi](../reference/api/messages.md), [PhoneApi](../reference/api/phone.md), [PcApi](../reference/api/pc.md) y [TruitchApi](../reference/api/truitch.md).

> **Sin verificar.** El móvil y el PC se han probado en el editor de escritorio, no en un juego exportado. Comprueba tu exportación antes de distribuirla.
