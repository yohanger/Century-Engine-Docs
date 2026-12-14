---
title: "Variable list"
sidebar_position: 15
---

Performs collection operations on a variable; query operations can use an output variable.

Command code: `variableArray`.

Category: Data.

## Authoring parameters

| Parameter | Selector | Declared options |
| --- | --- | --- |
| `id` | `variable` | — |
| `op` | `select` | `push`, `unshift`, `insert`, `setAt`, `pop`, `shift`, `removeAt`, `removeValue`, `at`, `length`, `includes`, `indexOf`, `sum`, `min`, `max`, `random`, `join`, `sort`, `reverse`, `shuffle`, `clear` |
| `idxSrc` | `select` | `const`, `variable` |
| `index` | `number` | — |
| `idxVar` | `variable` | — |
| `valSrc` | `select` | `const`, `text`, `literal`, `variable` |
| `value` | `number` | — |
| `text` | `text` | — |
| `literal` | `text` | — |
| `valVar` | `variable` | — |
| `sep` | `text` | — |
| `out` | `variable` | — |

The table combines the original command matrix with inspected current registry additions. Parameters are not all visible simultaneously. Defaults not inspected are not inferred.

## Compilation

Instruction classes recorded by the matrix: `STATE`, `HALT`. This is not a fixed bytecode listing for every enclosing program.
