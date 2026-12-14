---
title: "Sacar objeto guardado"
sidebar_position: 47
---

Solicita restaurar un objeto guardado hacia la mano o el mundo.

Código: `unstashItem`.

Categoría: Interacción y escena.

## Parámetros de autoría

| Parámetro | Selector | Opciones declaradas |
| --- | --- | --- |
| `rig` | `node` | — |
| `src` | `select` | `variable`, `node` |
| `var` | `variable` | — |
| `node` | `node` | — |
| `to` | `select` | `hand`, `world` |
| `slot` | `slot` | — |
| `where` | `select` | `ground`, `pos` |
| `pos` | `vec3` | — |
| `clear` | `bool` | — |
| `okSw` | `switch` | — |

La tabla combina la matriz original con incorporaciones del registro actual inspeccionadas. No todos los parámetros son visibles simultáneamente. No se infieren valores iniciales no inspeccionados.

## Compilación

Clases de instrucciones registradas por la matriz: `HOST_CALL`, `HALT`. No es un listado fijo de bytecode para cualquier programa que lo contenga.

Esta instrucción delega la operación sobre el mundo al host. Un objetivo o recurso válido sigue siendo necesario cuando el comando lo requiere.
