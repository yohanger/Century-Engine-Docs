---
title: "Animación y cinemáticas"
sidebar_position: 12
---

Un clip describe valores a lo largo del tiempo. Los tracks identifican destino y propiedad; las claves almacenan tiempo y valor. Timeline coordina objetivos de escena, mientras AnimationTree especializa la animación de mallas mediante estados, parámetros y recursos de mezcla. La animación Widget actúa sobre controles de un recurso. No asumas que un clip de un dominio puede controlar directamente todos los demás.

| Propiedad común registrada | Tipo | Valor inicial |
| --- | --- | --- |
| `position` | vec3 | `[0,0,0]` |
| `rotation` | vec3 (grados) | `[0,0,0]` |
| `scale` | vec3 | `[1,1,1]` |
| `visible` | bool | `true` |
| `active` | bool | `true` |

Los identificadores de interpolación incluyen `inOut`, `linear`, `in`, `out`, `bezier`, `back`, `bounce`, `elastic` y `cut`. Cut conserva el valor y salta en la clave. La disponibilidad se resuelve desde los canales registrados del objetivo. El editor no debe exponer una propiedad solo porque otro tipo de nodo la admita.

![Timeline del ejemplo: la posición de la puerta tiene dos claves.](/img/timeline-es.png)

## Crear una secuencia narrativa corta

Crea un Timeline y añade el objetivo de escena y la propiedad elegida. Define posición inicial y final en claves distintas. Previsualiza y comprueba el resultado; añade una secuencia de cámara después de que el movimiento básico funcione. Un Event puede utilizar el comando Timeline con su opción de espera para secuenciar lógica posterior. No interpretes que un clip omitido o interrumpido siempre alcanza el estado final deseado.

Durante simulación normal, Timeline actualiza antes de game.update y física; su retención de cuerpos horneados se aplica después de game.lateUpdate. El orden importa si varios sistemas escriben el mismo objetivo. Consulta [orden de ejecución](../fundamentals/execution-order.md), [API de Timeline](../reference/api/timeline.md) y [AnimationTree](../reference/nodes/animationtree.md).
