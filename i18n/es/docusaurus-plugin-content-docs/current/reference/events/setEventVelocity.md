---
title: "Establecer velocidad de evento"
sidebar_position: 81
---

Solicita velocidad de evento en espacio local o mundial con duración e interpolación.

Código: `setEventVelocity`.

Categoría: Movimiento.

## Parámetros de autoría

| Parámetro | Selector | Opciones declaradas |
| --- | --- | --- |
| `target` | `select` | `this`, `source`, `node` |
| `node` | `node` | — |
| `space` | `select` | `local`, `world` |
| `velocity` | `vec3` | — |
| `seconds` | `number` | — |
| `ease` | `select` | `linear`, `in`, `out`, `inOut` |
| `wait` | `bool` | — |

La tabla combina la matriz original con incorporaciones del registro actual inspeccionadas. No todos los parámetros son visibles simultáneamente. No se infieren valores iniciales no inspeccionados.

## Compilación

Clases de instrucciones registradas por la matriz: `HOST_CALL`, `HALT`. No es un listado fijo de bytecode para cualquier programa que lo contenga.

Esta instrucción delega la operación sobre el mundo al host. Un objetivo o recurso válido sigue siendo necesario cuando el comando lo requiere.
