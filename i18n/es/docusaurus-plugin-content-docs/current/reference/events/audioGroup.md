---
title: "Volumen de un grupo"
sidebar_position: 51
---

Cambia volumen o silencio del grupo de audio usando el tiempo seleccionado.

Código: `audioGroup`.

Categoría: Audio.

## Parámetros de autoría

| Parámetro | Selector | Opciones declaradas |
| --- | --- | --- |
| `group` | `audiogroup` | — |
| `volume` | `number` | — |
| `seconds` | `number` | — |
| `mute` | `select` | `keep`, `on`, `off` |
| `wait` | `bool` | — |

La tabla combina la matriz original con incorporaciones del registro actual inspeccionadas. No todos los parámetros son visibles simultáneamente. No se infieren valores iniciales no inspeccionados.

## Compilación

Clases de instrucciones registradas por la matriz: `HOST_CALL`, `HALT`. No es un listado fijo de bytecode para cualquier programa que lo contenga.

Esta instrucción delega la operación sobre el mundo al host. Un objetivo o recurso válido sigue siendo necesario cuando el comando lo requiere.
