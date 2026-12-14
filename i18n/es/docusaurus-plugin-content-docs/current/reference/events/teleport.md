---
title: "Teletransportar nodo"
sidebar_position: 43
---

Solicita reubicación hacia nodo o posición, con yaw opcional.

Código: `teleport`.

Categoría: Movimiento.

## Parámetros de autoría

| Parámetro | Selector | Opciones declaradas |
| --- | --- | --- |
| `target` | `node` | — |
| `mode` | `select` | `node`, `pos` |
| `node` | `node` | — |
| `pos` | `vec3` | — |
| `yaw` | `text` | — |

La tabla combina la matriz original con incorporaciones del registro actual inspeccionadas. No todos los parámetros son visibles simultáneamente. No se infieren valores iniciales no inspeccionados.

## Compilación

Clases de instrucciones registradas por la matriz: `HOST_CALL`, `HALT`. No es un listado fijo de bytecode para cualquier programa que lo contenga.

Esta instrucción delega la operación sobre el mundo al host. Un objetivo o recurso válido sigue siendo necesario cuando el comando lo requiere.
