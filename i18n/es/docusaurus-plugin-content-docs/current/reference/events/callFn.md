---
title: "Llamar función de script"
sidebar_position: 86
---

Solicita una función de script por nombre con argumentos configurados.

Código: `callFn`.

Categoría: Avanzado.

## Parámetros de autoría

| Parámetro | Selector | Opciones declaradas |
| --- | --- | --- |
| `name` | `text` | — |
| `args` | `text` | — |

La tabla combina la matriz original con incorporaciones del registro actual inspeccionadas. No todos los parámetros son visibles simultáneamente. No se infieren valores iniciales no inspeccionados.

## Compilación

Clases de instrucciones registradas por la matriz: `HOST_CALL`, `HALT`. No es un listado fijo de bytecode para cualquier programa que lo contenga.

Esta instrucción delega la operación sobre el mundo al host. Un objetivo o recurso válido sigue siendo necesario cuando el comando lo requiere.
