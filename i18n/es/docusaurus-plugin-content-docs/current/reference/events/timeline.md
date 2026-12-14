---
title: "Reproducir timeline (cinemática)"
sidebar_position: 57
---

Solicita reproducir Timeline con velocidad y posición inicial configuradas, con espera opcional.

Código: `timeline`.

Categoría: Animación.

## Parámetros de autoría

| Parámetro | Selector | Opciones declaradas |
| --- | --- | --- |
| `timeline` | `timeline` | — |
| `wait` | `bool` | — |
| `speed` | `number` | — |
| `from` | `number` | — |

La tabla combina la matriz original con incorporaciones del registro actual inspeccionadas. No todos los parámetros son visibles simultáneamente. No se infieren valores iniciales no inspeccionados.

`wait` comienza en true, `speed` en 1 (0.1–8) y `from` en 0 segundos. La espera permite ordenar comandos posteriores. No asumas finalización natural si el Timeline puede detenerse u omitirse.

## Compilación

Clases de instrucciones registradas por la matriz: `HOST_CALL`, `HALT`. No es un listado fijo de bytecode para cualquier programa que lo contenga.

Esta instrucción delega la operación sobre el mundo al host. Un objetivo o recurso válido sigue siendo necesario cuando el comando lo requiere.
