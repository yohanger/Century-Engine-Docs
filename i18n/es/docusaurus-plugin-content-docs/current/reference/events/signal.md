---
title: "Emitir señal"
sidebar_position: 17
---

Emite una señal por nombre, opcionalmente con datos de un origen configurado.

Código: `signal`.

Categoría: Avanzado.

## Parámetros de autoría

| Parámetro | Selector | Opciones declaradas |
| --- | --- | --- |
| `targetSource` | `select` | `global`, `instance`, `variable` |
| `targetInstance` | `text` | — |
| `targetVar` | `variable` | — |
| `name` | `signal` | — |
| `dataSrc` | `select` | `none`, `number`, `text`, `variable`, `received` |
| `value` | `number` | — |
| `text` | `text` | — |
| `dataVar` | `variable` | — |
| `wait` | `bool` | — |

La tabla combina la matriz original con incorporaciones del registro actual inspeccionadas. No todos los parámetros son visibles simultáneamente. No se infieren valores iniciales no inspeccionados.

`targetSource` tiene valor inicial `global`. Para `instance`, indica identidad de instancia; para `variable`, elige la variable que la contiene. Emitir anuncia datos; no ejecuta otra operación nativa. `wait` comienza en false.

## Compilación

Clases de instrucciones registradas por la matriz: `STATE`, `HALT`. No es un listado fijo de bytecode para cualquier programa que lo contenga.
