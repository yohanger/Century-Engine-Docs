---
title: "Subtítulo"
sidebar_position: 53
---

Muestra un subtítulo con tiempo, posición y transiciones.

Código: `caption`.

Categoría: Mensajes.

## Parámetros de autoría

| Parámetro | Selector | Opciones declaradas |
| --- | --- | --- |
| `text` | `textarea` | — |
| `seconds` | `number` | — |
| `pos` | `select` | `bottom`, `center`, `top` |
| `wait` | `bool` | — |
| `enter` | `select` | (vacío), `none`, `fade`, `rise`, `pop`, `slide` |
| `exit` | `select` | (vacío), `none`, `fade`, `sink`, `shrink`, `slide` |
| `animTime` | `number` | — |

La tabla combina la matriz original con incorporaciones del registro actual inspeccionadas. No todos los parámetros son visibles simultáneamente. No se infieren valores iniciales no inspeccionados.

## Compilación

Clases de instrucciones registradas por la matriz: `HOST_CALL`, `HALT`. No es un listado fijo de bytecode para cualquier programa que lo contenga.

Esta instrucción delega la operación sobre el mundo al host. Un objetivo o recurso válido sigue siendo necesario cuando el comando lo requiere.
