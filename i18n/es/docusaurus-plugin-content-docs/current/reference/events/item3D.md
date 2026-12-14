---
title: "Objeto 3D de Database"
sidebar_position: 36
---

Solicita recoger, usar, guardar o sacar un objeto 3D y registro configurado.

Código: `item3D`.

Categoría: Personajes e inventario.

## Parámetros de autoría

| Parámetro | Selector | Opciones declaradas |
| --- | --- | --- |
| `rig` | `node` | — |
| `action` | `select` | `pickup`, `use`, `store`, `take` |
| `node` | `node` | — |
| `item` | `ref` | — |
| `slot` | `slot` | — |
| `target` | `ref` | — |
| `msg` | `bool` | — |

La tabla combina la matriz original con incorporaciones del registro actual inspeccionadas. No todos los parámetros son visibles simultáneamente. No se infieren valores iniciales no inspeccionados.

## Compilación

Clases de instrucciones registradas por la matriz: `HOST_CALL`, `HALT`. No es un listado fijo de bytecode para cualquier programa que lo contenga.

Esta instrucción delega la operación sobre el mundo al host. Un objetivo o recurso válido sigue siendo necesario cuando el comando lo requiere.
