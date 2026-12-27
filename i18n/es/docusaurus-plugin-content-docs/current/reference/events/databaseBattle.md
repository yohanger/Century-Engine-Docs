---
title: "Combate de Database"
sidebar_position: 87
---

Inicia, avanza o termina un combate con enemigos de Database. Admite de uno a ocho enemigos y solo puede haber un combate activo.

Código: `databaseBattle`.

Categoría: Personajes e inventario.

## Parámetros de autoría

| Parámetro | Selector | Opciones declaradas |
| --- | --- | --- |
| `action` | `select` | `start`, `turn`, `end` |
| `enemies` | `list` | — |
| `encounter` | `bool` | — |
| `chance` | `number` | — |
| `wait` | `bool` | — |
| `victory` | `switch` | — |

La tabla combina la matriz original con incorporaciones del registro actual inspeccionadas. No todos los parámetros son visibles simultáneamente. No se infieren valores iniciales no inspeccionados.

## Compilación

Clases de instrucciones registradas por la matriz: `HOST_CALL`, `HALT`. No es un listado fijo de bytecode para cualquier programa que lo contenga.

Esta instrucción delega la operación sobre el mundo al host. Un objetivo o recurso válido sigue siendo necesario cuando el comando lo requiere.
