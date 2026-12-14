---
title: "Modificar Input Map"
sidebar_position: 6
---

Habilita, deshabilita, vincula, reasigna o restablece una acción de entrada.

Código: `inputAction`.

Categoría: Flujo.

## Parámetros de autoría

| Parámetro | Selector | Opciones declaradas |
| --- | --- | --- |
| `action` | `action` | — |
| `op` | `select` | `disable`, `enable`, `bind`, `rebind`, `reset` |
| `key` | `key` | — |

La tabla combina la matriz original con incorporaciones del registro actual inspeccionadas. No todos los parámetros son visibles simultáneamente. No se infieren valores iniciales no inspeccionados.

## Compilación

Clases de instrucciones registradas por la matriz: `HOST_CALL`, `HALT`. No es un listado fijo de bytecode para cualquier programa que lo contenga.

Esta instrucción delega la operación sobre el mundo al host. Un objetivo o recurso válido sigue siendo necesario cuando el comando lo requiere.
