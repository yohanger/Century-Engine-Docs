---
title: "Reproducir sonido"
sidebar_position: 49
---

Solicita reproducir un clip con grupo, pitch y volumen seleccionados.

Código: `sound`.

Categoría: Audio.

## Parámetros de autoría

| Parámetro | Selector | Opciones declaradas |
| --- | --- | --- |
| `clip` | `audio` | — |
| `group` | `audiogroup` | — |
| `volume` | `number` | — |
| `pitch` | `number` | — |
| `loop` | `bool` | — |
| `wait` | `bool` | — |

La tabla combina la matriz original con incorporaciones del registro actual inspeccionadas. No todos los parámetros son visibles simultáneamente. No se infieren valores iniciales no inspeccionados.

## Compilación

Clases de instrucciones registradas por la matriz: `HOST_CALL`, `HALT`. No es un listado fijo de bytecode para cualquier programa que lo contenga.

Esta instrucción delega la operación sobre el mundo al host. Un objetivo o recurso válido sigue siendo necesario cuando el comando lo requiere.
