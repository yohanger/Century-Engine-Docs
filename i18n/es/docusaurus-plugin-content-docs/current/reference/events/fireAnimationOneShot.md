---
title: "Fire OneShot"
sidebar_position: 67
---

Solicita activar una operación OneShot del árbol de animación seleccionado.

Código: `fireAnimationOneShot`.

Categoría: Animación.

## Parámetros de autoría

| Parámetro | Selector | Opciones declaradas |
| --- | --- | --- |
| `node` | `node` | — |
| `tree` | `animationTreeTarget` | — |
| `blendTreeResource` | `animationTreeResource` | — |
| `internal` | `animationTreeInternal` | — |

La tabla combina la matriz original con incorporaciones del registro actual inspeccionadas. No todos los parámetros son visibles simultáneamente. No se infieren valores iniciales no inspeccionados.

## Compilación

Clases de instrucciones registradas por la matriz: `HOST_CALL`, `HALT`. No es un listado fijo de bytecode para cualquier programa que lo contenga.

Esta instrucción delega la operación sobre el mundo al host. Un objetivo o recurso válido sigue siendo necesario cuando el comando lo requiere.
