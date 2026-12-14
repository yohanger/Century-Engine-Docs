---
title: "Sacar del view model"
sidebar_position: 45
---

Libera un nodo o contenido de ranura soltando o lanzando hacia un destino configurado.

Código: `viewModelRelease`.

Categoría: Interacción y escena.

## Parámetros de autoría

| Parámetro | Selector | Opciones declaradas |
| --- | --- | --- |
| `rig` | `node` | — |
| `what` | `select` | `node`, `slot`, `all` |
| `node` | `node` | — |
| `slot` | `slot` | — |
| `how` | `select` | `drop`, `throw` |
| `speed` | `number` | — |
| `where` | `select` | `ground`, `pos` |
| `pos` | `vec3` | — |
| `seconds` | `number` | — |
| `wait` | `bool` | — |

La tabla combina la matriz original con incorporaciones del registro actual inspeccionadas. No todos los parámetros son visibles simultáneamente. No se infieren valores iniciales no inspeccionados.

## Compilación

Clases de instrucciones registradas por la matriz: `HOST_CALL`, `HALT`. No es un listado fijo de bytecode para cualquier programa que lo contenga.

Esta instrucción delega la operación sobre el mundo al host. Un objetivo o recurso válido sigue siendo necesario cuando el comando lo requiere.
