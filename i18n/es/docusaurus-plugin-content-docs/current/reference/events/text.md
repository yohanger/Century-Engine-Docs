---
title: "Mostrar texto"
sidebar_position: 2
---

Presenta diálogo con hablante, voz y estilos opcionales.

Código: `text`.

Categoría: Mensajes.

## Parámetros de autoría

| Parámetro | Selector | Opciones declaradas |
| --- | --- | --- |
| `widget` | `ui` | — |
| `speaker` | `text` | — |
| `text` | `textarea` | — |
| `pos` | `select` | `bottom`, `center`, `top`, `float` |
| `playerInput` | `select` | `dialogue`, `free` |
| `seconds` | `number` | — |
| `wait` | `bool` | — |
| `loc` | `lockey` | — |
| `voice` | `audio` | — |
| `voiceAdvance` | `bool` | — |
| `voiceGroup` | `audiogroup` | — |
| `enter` | `select` | (vacío), `none`, `fade`, `rise`, `pop`, `slide` |
| `exit` | `select` | (vacío), `none`, `fade`, `sink`, `shrink`, `slide` |
| `animTime` | `number` | — |
| `dialogStyle` | `bool` | — |
| `bgColor` | `color` | — |
| `bgAlpha` | `number` | — |
| `borderColor` | `color` | — |
| `borderAlpha` | `number` | — |
| `borderRadius` | `number` | — |
| `textColor` | `color` | — |
| `fontSize` | `number` | — |
| `fontFamily` | `select` | `default`, `monospace`, `serif`, `handwriting`, `pixel` |
| `textAlign` | `select` | `left`, `center`, `right` |
| `textSpeed` | `number` | — |
| `textGradient` | `select` | `none`, `fire`, `ice`, `magic`, `nature`, `gold`, `neon`, `dark`, `rainbow` |
| `textEntrance` | `select` | `none`, `pop`, `fade`, `slide-up`, `slide-down`, `swing` |
| `textAnimation` | `select` | `none`, `wobble`, `shake`, `bounce`, `wave`, `pulse`, `float` |
| `nodeAnimation` | `select` | `none`, `wobble`, `shake`, `bounce`, `pulse`, `float`, `flash` |

La tabla combina la matriz original con incorporaciones del registro actual inspeccionadas. No todos los parámetros son visibles simultáneamente. No se infieren valores iniciales no inspeccionados.

El selector opcional `widget` elige el recurso de presentación de diálogo. Hablante, texto y localización no cambian la identidad de la instancia Widget. `playerInput` empieza en `dialogue`: el jugador se detiene hasta cerrar el texto. Con `free` el texto es un pensamiento: no captura el teclado ni el ratón, el jugador sigue moviéndose y se quita solo. `seconds` fija cuánto permanece; `0` usa la longitud del texto, o la voz si la hay. Con `wait` desmarcado, el evento continúa mientras el pensamiento sigue en pantalla. Un texto nuevo o una elección sustituye al pensamiento actual.

## Compilación

Clases de instrucciones registradas por la matriz: `HOST_CALL`, `HALT`. No es un listado fijo de bytecode para cualquier programa que lo contenga.

Esta instrucción delega la operación sobre el mundo al host. Un objetivo o recurso válido sigue siendo necesario cuando el comando lo requiere.
