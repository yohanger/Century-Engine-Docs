---
title: "Controlar luz"
sidebar_position: 79
---

Solicita cambios de luz mediante nodo o tag y ajustes opcionales de color, energía o alcance.

Código: `light`.

Categoría: Mundo.

## Parámetros de autoría

| Parámetro | Selector | Opciones declaradas |
| --- | --- | --- |
| `node` | `node` | — |
| `tag` | `text` | — |
| `state` | `select` | `keep`, `on`, `off`, `toggle` |
| `setColor` | `bool` | — |
| `color` | `color` | — |
| `setEnergy` | `bool` | — |
| `energy` | `number` | — |
| `setRange` | `bool` | — |
| `range` | `number` | — |
| `seconds` | `number` | — |
| `wait` | `bool` | — |

La tabla combina la matriz original con incorporaciones del registro actual inspeccionadas. No todos los parámetros son visibles simultáneamente. No se infieren valores iniciales no inspeccionados.

## Compilación

Clases de instrucciones registradas por la matriz: `HOST_CALL`, `HALT`. No es un listado fijo de bytecode para cualquier programa que lo contenga.

Esta instrucción delega la operación sobre el mundo al host. Un objetivo o recurso válido sigue siendo necesario cuando el comando lo requiere.
