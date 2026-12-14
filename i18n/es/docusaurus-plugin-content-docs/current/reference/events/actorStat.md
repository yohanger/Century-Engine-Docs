---
title: "Cambiar vida / energía"
sidebar_position: 29
---

Modifica HP o MP de un actor mediante la operación seleccionada.

Código: `actorStat`.

Categoría: Personajes e inventario.

## Parámetros de autoría

| Parámetro | Selector | Opciones declaradas |
| --- | --- | --- |
| `actor` | `ref` | — |
| `stat` | `select` | `hp`, `mp` |
| `op` | `select` | `add`, `sub`, `full` |
| `n` | `number` | — |

La tabla combina la matriz original con incorporaciones del registro actual inspeccionadas. No todos los parámetros son visibles simultáneamente. No se infieren valores iniciales no inspeccionados.

## Compilación

Clases de instrucciones registradas por la matriz: `HOST_CALL`, `HALT`. No es un listado fijo de bytecode para cualquier programa que lo contenga.

Esta instrucción delega la operación sobre el mundo al host. Un objetivo o recurso válido sigue siendo necesario cuando el comando lo requiere.
