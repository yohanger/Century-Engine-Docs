---
title: "Guardar objeto en variable"
sidebar_position: 46
---

Solicita almacenar un objeto sostenido o referenciado mediante variable de salida e interruptor de resultado.

Código: `stashItem`.

Categoría: Interacción y escena.

## Parámetros de autoría

| Parámetro | Selector | Opciones declaradas |
| --- | --- | --- |
| `rig` | `node` | — |
| `what` | `select` | `hand`, `node` |
| `slot` | `slot` | — |
| `node` | `node` | — |
| `out` | `variable` | — |
| `okSw` | `switch` | — |

La tabla combina la matriz original con incorporaciones del registro actual inspeccionadas. No todos los parámetros son visibles simultáneamente. No se infieren valores iniciales no inspeccionados.

## Compilación

Clases de instrucciones registradas por la matriz: `HOST_CALL`, `HALT`. No es un listado fijo de bytecode para cualquier programa que lo contenga.

Esta instrucción delega la operación sobre el mundo al host. Un objetivo o recurso válido sigue siendo necesario cuando el comando lo requiere.
