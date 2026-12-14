---
title: "Match (casos)"
sidebar_position: 8
---

Selecciona un caso según el origen del valor configurado, con rama predeterminada opcional.

Código: `match`.

Categoría: Flujo.

## Parámetros de autoría

| Parámetro | Selector | Opciones declaradas |
| --- | --- | --- |
| `src` | `select` | `variable`, `number`, `text`, `bool`, `signal`, `script` |
| `variable` | `variable` | — |
| `value` | `number` | — |
| `text` | `text` | — |
| `flag` | `select` | `true`, `false` |
| `signalField` | `text` | — |
| `expr` | `text` | — |
| `cases` | `matchcases` | — |
| `hasDefault` | `bool` | — |

La tabla combina la matriz original con incorporaciones del registro actual inspeccionadas. No todos los parámetros son visibles simultáneamente. No se infieren valores iniciales no inspeccionados.

## Compilación

Clases de instrucciones registradas por la matriz: `SELECT`, `JUMP`, `HALT`. No es un listado fijo de bytecode para cualquier programa que lo contenga.
