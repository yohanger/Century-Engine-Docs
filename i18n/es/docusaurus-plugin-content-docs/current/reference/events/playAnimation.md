---
title: "Reproducir animación"
sidebar_position: 62
---

Solicita reproducir clip con repetición, velocidad, fundidos, capa y espera opcional.

Código: `playAnimation`.

Categoría: Animación.

## Parámetros de autoría

| Parámetro | Selector | Opciones declaradas |
| --- | --- | --- |
| `node` | `node` | — |
| `clip` | `animation` | — |
| `loop` | `select` | `clip`, `yes`, `no` |
| `speed` | `number` | — |
| `fade` | `number` | — |
| `from` | `number` | — |
| `layer` | `text` | — |
| `mask` | `text` | — |
| `weight` | `number` | — |
| `wait` | `bool` | — |

La tabla combina la matriz original con incorporaciones del registro actual inspeccionadas. No todos los parámetros son visibles simultáneamente. No se infieren valores iniciales no inspeccionados.

## Compilación

Clases de instrucciones registradas por la matriz: `HOST_CALL`, `HALT`. No es un listado fijo de bytecode para cualquier programa que lo contenga.

Esta instrucción delega la operación sobre el mundo al host. Un objetivo o recurso válido sigue siendo necesario cuando el comando lo requiere.
