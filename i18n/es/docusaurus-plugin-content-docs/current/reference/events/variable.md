---
title: "Variable"
sidebar_position: 14
---

Modifica una variable usando la operación y origen del valor seleccionados, incluyendo otra variable, expresión o señal recibida.

Código: `variable`.

Categoría: Datos.

## Parámetros de autoría

| Parámetro | Selector | Opciones declaradas |
| --- | --- | --- |
| `id` | `variable` | — |
| `op` | `select` | `set`, `add`, `sub`, `mul`, `div`, `mod` |
| `src` | `select` | `const`, `text`, `bool`, `list`, `variable`, `random`, `script`, `signal` |
| `signalField` | `text` | — |
| `value` | `number` | — |
| `text` | `text` | — |
| `flag` | `select` | `true`, `false` |
| `list` | `text` | — |
| `id2` | `variable` | — |
| `min` | `number` | — |
| `max` | `number` | — |
| `expr` | `text` | — |

La tabla combina la matriz original con incorporaciones del registro actual inspeccionadas. No todos los parámetros son visibles simultáneamente. No se infieren valores iniciales no inspeccionados.

## Compilación

Clases de instrucciones registradas por la matriz: `STATE`, `HALT`. No es un listado fijo de bytecode para cualquier programa que lo contenga.
