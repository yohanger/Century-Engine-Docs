---
title: "Cambiar objetos / armas / armaduras"
sidebar_position: 26
---

Modifica la cantidad de un objeto, arma o armadura mediante el origen seleccionado.

Código: `items`.

Categoría: Personajes e inventario.

## Parámetros de autoría

| Parámetro | Selector | Opciones declaradas |
| --- | --- | --- |
| `kind` | `select` | `items`, `weapons`, `armors` |
| `item` | `ref` | — |
| `weapon` | `ref` | — |
| `armor` | `ref` | — |
| `op` | `select` | `add`, `sub`, `set`, `all` |
| `nsrc` | `select` | `const`, `variable` |
| `n` | `number` | — |
| `nvar` | `variable` | — |
| `msg` | `bool` | — |

La tabla combina la matriz original con incorporaciones del registro actual inspeccionadas. No todos los parámetros son visibles simultáneamente. No se infieren valores iniciales no inspeccionados.

## Compilación

Clases de instrucciones registradas por la matriz: `HOST_CALL`, `HALT`. No es un listado fijo de bytecode para cualquier programa que lo contenga.

Esta instrucción delega la operación sobre el mundo al host. Un objetivo o recurso válido sigue siendo necesario cuando el comando lo requiere.
