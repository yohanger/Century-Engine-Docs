---
title: "Mostrar opciones"
sidebar_position: 3
---

Presenta opciones y selecciona una rama configurada; la cancelación tiene selector propio.

Código: `choices`.

Categoría: Mensajes.

## Parámetros de autoría

| Parámetro | Selector | Opciones declaradas |
| --- | --- | --- |
| `widget` | `ui` | — |
| `options` | `stringlist` | — |
| `cancel` | `select` | `-1`, `0`, `1`, `2`, `3` |
| `prompt` | `text` | — |
| `enter` | `select` | (vacío), `none`, `fade`, `rise`, `pop`, `slide` |
| `exit` | `select` | (vacío), `none`, `fade`, `sink`, `shrink`, `slide` |
| `animTime` | `number` | — |

La tabla combina la matriz original con incorporaciones del registro actual inspeccionadas. No todos los parámetros son visibles simultáneamente. No se infieren valores iniciales no inspeccionados.

El selector opcional `widget` elige la presentación de opciones. El host rechaza otra solicitud de diálogo/opciones activa en vez de reemplazarla silenciosamente.

## Compilación

Clases de instrucciones registradas por la matriz: `SELECT`, `JUMP`, `HALT`. No es un listado fijo de bytecode para cualquier programa que lo contenga.
