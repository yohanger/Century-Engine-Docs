---
title: "Misiones y documentos"
sidebar_position: 41
---

Modifica progreso de misión o colección de documentos mediante el diario.

Código: `journal`.

Categoría: Personajes e inventario.

## Parámetros de autoría

| Parámetro | Selector | Opciones declaradas |
| --- | --- | --- |
| `kind` | `select` | `quest`, `lore` |
| `quest` | `ref` | — |
| `qa` | `select` | `start`, `objective`, `complete`, `fail`, `reset` |
| `obj` | `number` | — |
| `lore` | `ref` | — |
| `la` | `select` | `collect`, `remove` |
| `msg` | `bool` | — |

La tabla combina la matriz original con incorporaciones del registro actual inspeccionadas. No todos los parámetros son visibles simultáneamente. No se infieren valores iniciales no inspeccionados.

## Compilación

Clases de instrucciones registradas por la matriz: `HOST_CALL`, `HALT`. No es un listado fijo de bytecode para cualquier programa que lo contenga.

Esta instrucción delega la operación sobre el mundo al host. Un objetivo o recurso válido sigue siendo necesario cuando el comando lo requiere.
