---
title: "Mover nodo"
sidebar_position: 80
---

Solicita mover un nodo a posición relativa o absoluta con duración y espera.

Código: `nodeMove`.

Categoría: Movimiento.

## Parámetros de autoría

| Parámetro | Selector | Opciones declaradas |
| --- | --- | --- |
| `node` | `node` | — |
| `rel` | `bool` | — |
| `pos` | `vec3` | — |
| `seconds` | `number` | — |
| `wait` | `bool` | — |

La tabla combina la matriz original con incorporaciones del registro actual inspeccionadas. No todos los parámetros son visibles simultáneamente. No se infieren valores iniciales no inspeccionados.

## Compilación

Clases de instrucciones registradas por la matriz: `HOST_CALL`, `HALT`. No es un listado fijo de bytecode para cualquier programa que lo contenga.

Esta instrucción delega la operación sobre el mundo al host. Un objetivo o recurso válido sigue siendo necesario cuando el comando lo requiere.
