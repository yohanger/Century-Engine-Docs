---
title: "Guardar partida"
sidebar_position: 20
---

Solicita guardar usando el origen de ranura seleccionado e interruptor de resultado opcional.

Código: `saveGame`.

Categoría: Interacción y escena.

## Parámetros de autoría

| Parámetro | Selector | Opciones declaradas |
| --- | --- | --- |
| `slotSrc` | `select` | `const`, `variable`, `last`, `auto` |
| `slot` | `number` | — |
| `slotVar` | `variable` | — |
| `name` | `text` | — |
| `ok` | `switch` | — |

La tabla combina la matriz original con incorporaciones del registro actual inspeccionadas. No todos los parámetros son visibles simultáneamente. No se infieren valores iniciales no inspeccionados.

## Compilación

Clases de instrucciones registradas por la matriz: `HOST_CALL`, `HALT`. No es un listado fijo de bytecode para cualquier programa que lo contenga.

Esta instrucción delega la operación sobre el mundo al host. Un objetivo o recurso válido sigue siendo necesario cuando el comando lo requiere.
