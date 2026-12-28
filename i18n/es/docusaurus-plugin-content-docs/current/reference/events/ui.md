---
title: "Mostrar / cerrar interfaz"
sidebar_position: 56
---

Crea, monta, controla o destruye una presentación Widget; destino y acción determinan la operación.

Código: `ui`.

Categoría: Interacción y escena.

## Parámetros de autoría

| Parámetro | Selector | Opciones declaradas |
| --- | --- | --- |
| `action` | `select` | `open`, `close`, `toggle`, `setVariable`, `playAnimation`, `stopAnimation`, `create`, `attach`, `detach`, `visible`, `setProperty`, `call`, `input`, `destroy` |
| `target` | `select` | `resource`, `configured`, `instance`, `variable`, `node` |
| `role` | `select` | `phone`, `inventory`, `pauseMenu`, `gameOver` |
| `ui` | `ui` | — |
| `targetInstance` | `text` | — |
| `targetVar` | `variable` | — |
| `widgetNode` | `node` | — |
| `entryId` | `text` | — |
| `scope` | `select` | `execution`, `session` |
| `out` | `variable` | — |
| `control` | `text` | — |
| `property` | `text` | — |
| `functionName` | `text` | — |
| `args` | `text` | — |
| `visible` | `bool` | — |
| `zOrder` | `number` | — |
| `variableName` | `text` | — |
| `value` | `text` | — |
| `animation` | `text` | — |
| `props` | `text` | — |
| `inputMode` | `select` | `game`, `ui`, `both` |
| `pause` | `bool` | — |
| `wait` | `bool` | — |

La tabla combina la matriz original con incorporaciones del registro actual inspeccionadas. No todos los parámetros son visibles simultáneamente. No se infieren valores iniciales no inspeccionados.

El registro actual comienza con `action: open`, `target: resource`, `role: phone`, `scope: execution`, `inputMode: both`, `pause: false` y `wait: false`. Destino configured selecciona rol de GameManager; instance requiere identidad; node requiere nodo Widget e ID de entrada. `args` es texto JSON array para call; `value` es texto JSON para setProperty/setVariable. `scope` distingue propiedad de ejecución y sesión. La matriz antigua enumeraba acciones Canvas y campo modal; no son entradas del catálogo actual. Esta tabla describe metadatos editoriales, no todos los comportamientos históricos. `inputMode` aparece como **Cursor del ratón**: `game` no muestra el cursor y el jugador sigue jugando; `ui` lo muestra y el jugador no se mueve; `both` lo muestra y el jugador puede moverse.

## Compilación

Clases de instrucciones registradas por la matriz: `HOST_CALL`, `HALT`. No es un listado fijo de bytecode para cualquier programa que lo contenga.

Esta instrucción delega la operación sobre el mundo al host. Un objetivo o recurso válido sigue siendo necesario cuando el comando lo requiere.
