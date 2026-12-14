---
title: "Cambiar nivel / experiencia"
sidebar_position: 30
---

Modifica la cantidad de nivel o experiencia del actor seleccionado.

Código: `level`.

Categoría: Personajes e inventario.

## Parámetros de autoría

| Parámetro | Selector | Opciones declaradas |
| --- | --- | --- |
| `actor` | `ref` | — |
| `what` | `select` | `level`, `exp` |
| `op` | `select` | `add`, `sub`, `set` |
| `n` | `number` | — |

La tabla combina la matriz original con incorporaciones del registro actual inspeccionadas. No todos los parámetros son visibles simultáneamente. No se infieren valores iniciales no inspeccionados.

## Compilación

Clases de instrucciones registradas por la matriz: `HOST_CALL`, `HALT`. No es un listado fijo de bytecode para cualquier programa que lo contenga.

Esta instrucción delega la operación sobre el mundo al host. Un objetivo o recurso válido sigue siendo necesario cuando el comando lo requiere.
