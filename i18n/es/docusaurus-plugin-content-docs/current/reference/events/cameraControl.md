---
title: "Controlar cámara"
sidebar_position: 58
---

Solicita activar, cambiar o liberar cámara con política de destino y transición.

Código: `cameraControl`.

Categoría: Mundo.

## Parámetros de autoría

| Parámetro | Selector | Opciones declaradas |
| --- | --- | --- |
| `action` | `select` | `activate`, `change`, `release` |
| `node` | `node` | — |
| `to` | `select` | `keep`, `base`, `camera3d`, `previous`, `pose` |
| `cameraId` | `node` | — |
| `seconds` | `number` | — |
| `ease` | `select` | `inOut`, `linear` |

La tabla combina la matriz original con incorporaciones del registro actual inspeccionadas. No todos los parámetros son visibles simultáneamente. No se infieren valores iniciales no inspeccionados.

## Compilación

Clases de instrucciones registradas por la matriz: `HOST_CALL`, `HALT`. No es un listado fijo de bytecode para cualquier programa que lo contenga.

Esta instrucción delega la operación sobre el mundo al host. Un objetivo o recurso válido sigue siendo necesario cuando el comando lo requiere.
