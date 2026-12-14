---
title: "Mover al view model"
sidebar_position: 44
---

Mueve un nodo a una ranura del view model con opciones de transformación y tiempo.

Código: `viewModel`.

Categoría: Interacción y escena.

## Parámetros de autoría

| Parámetro | Selector | Opciones declaradas |
| --- | --- | --- |
| `rig` | `node` | — |
| `node` | `node` | — |
| `slot` | `slot` | — |
| `pos` | `vec3` | — |
| `rot` | `vec3` | — |
| `scale` | `number` | — |
| `seconds` | `number` | — |
| `wait` | `bool` | — |

La tabla combina la matriz original con incorporaciones del registro actual inspeccionadas. No todos los parámetros son visibles simultáneamente. No se infieren valores iniciales no inspeccionados.

## Compilación

Clases de instrucciones registradas por la matriz: `HOST_CALL`, `HALT`. No es un listado fijo de bytecode para cualquier programa que lo contenga.

Esta instrucción delega la operación sobre el mundo al host. Un objetivo o recurso válido sigue siendo necesario cuando el comando lo requiere.
