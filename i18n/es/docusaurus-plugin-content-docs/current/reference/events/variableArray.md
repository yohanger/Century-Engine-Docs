---
title: "Variable: lista"
sidebar_position: 15
---

Realiza operaciones de colección sobre una variable; las consultas pueden usar una variable de salida.

Código: `variableArray`.

Categoría: Datos.

## Parámetros de autoría

| Parámetro | Selector | Opciones declaradas |
| --- | --- | --- |
| `id` | `variable` | — |
| `op` | `select` | `push`, `unshift`, `insert`, `setAt`, `pop`, `shift`, `removeAt`, `removeValue`, `at`, `length`, `includes`, `indexOf`, `sum`, `min`, `max`, `random`, `join`, `sort`, `reverse`, `shuffle`, `clear` |
| `idxSrc` | `select` | `const`, `variable` |
| `index` | `number` | — |
| `idxVar` | `variable` | — |
| `valSrc` | `select` | `const`, `text`, `literal`, `variable` |
| `value` | `number` | — |
| `text` | `text` | — |
| `literal` | `text` | — |
| `valVar` | `variable` | — |
| `sep` | `text` | — |
| `out` | `variable` | — |

La tabla combina la matriz original con incorporaciones del registro actual inspeccionadas. No todos los parámetros son visibles simultáneamente. No se infieren valores iniciales no inspeccionados.

## Compilación

Clases de instrucciones registradas por la matriz: `STATE`, `HALT`. No es un listado fijo de bytecode para cualquier programa que lo contenga.
