---
title: "Get Animation Parameter"
sidebar_position: 65
---

Lee un parámetro del árbol de animación hacia una variable configurada.

Código: `getAnimationParameter`.

Categoría: Animación.

## Parámetros de autoría

| Parámetro | Selector | Opciones declaradas |
| --- | --- | --- |
| `node` | `node` | — |
| `tree` | `animationTreeTarget` | — |
| `blendTreeResource` | `animationTreeResource` | — |
| `parameter` | `animationTreeParameter` | — |
| `variable` | `variable` | — |

La tabla combina la matriz original con incorporaciones del registro actual inspeccionadas. No todos los parámetros son visibles simultáneamente. No se infieren valores iniciales no inspeccionados.

## Compilación

Clases de instrucciones registradas por la matriz: `HOST_CALL`, `HALT`. No es un listado fijo de bytecode para cualquier programa que lo contenga.

Esta instrucción delega la operación sobre el mundo al host. Un objetivo o recurso válido sigue siendo necesario cuando el comando lo requiere.
