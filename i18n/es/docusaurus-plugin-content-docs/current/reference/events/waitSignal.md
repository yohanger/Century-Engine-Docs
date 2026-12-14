---
title: "Esperar señal"
sidebar_position: 18
---

Espera una señal por nombre con timeout y salidas o ramas opcionales.

Código: `waitSignal`.

Categoría: Avanzado.

## Parámetros de autoría

| Parámetro | Selector | Opciones declaradas |
| --- | --- | --- |
| `targetSource` | `select` | `global`, `instance`, `variable` |
| `targetInstance` | `text` | — |
| `targetVar` | `variable` | — |
| `flow` | `bool` | — |
| `name` | `signal` | — |
| `timeout` | `number` | — |
| `out` | `variable` | — |
| `okSw` | `switch` | — |

La tabla combina la matriz original con incorporaciones del registro actual inspeccionadas. No todos los parámetros son visibles simultáneamente. No se infieren valores iniciales no inspeccionados.

`targetSource` comienza en `global`; destinos dirigidos usan instancia o variable. Los comandos nuevos comienzan con `flow: true` y ramas received/timeout. Timeout cero espera sin límite; los antiguos sin flow conservan modo lineal.

## Compilación

Clases de instrucciones registradas por la matriz: `SELECT`, `RESTORE`, `JUMP`, `HALT`. No es un listado fijo de bytecode para cualquier programa que lo contenga.
