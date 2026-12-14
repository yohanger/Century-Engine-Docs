---
title: "Ir a otra escena"
sidebar_position: 48
---

Solicita transición de escena con destino y configuración de fundidos.

Código: `scene`.

Categoría: Interacción y escena.

## Parámetros de autoría

| Parámetro | Selector | Opciones declaradas |
| --- | --- | --- |
| `scene` | `scene` | — |
| `target` | `text` | — |
| `where` | `select` | `none`, `spawn`, `pos` |
| `tag` | `text` | — |
| `pos` | `vec3` | — |
| `yaw` | `text` | — |
| `fadeOut` | `number` | — |
| `fadeIn` | `number` | — |
| `color` | `color` | — |

La tabla combina la matriz original con incorporaciones del registro actual inspeccionadas. No todos los parámetros son visibles simultáneamente. No se infieren valores iniciales no inspeccionados.

## Compilación

Clases de instrucciones registradas por la matriz: `HOST_CALL`, `HALT`. No es un listado fijo de bytecode para cualquier programa que lo contenga.

Esta instrucción delega la operación sobre el mundo al host. Un objetivo o recurso válido sigue siendo necesario cuando el comando lo requiere.
