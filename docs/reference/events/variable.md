---
title: "Variable"
sidebar_position: 14
---

Modifies a variable using the selected operation and value source, including another variable, expression or received signal.

Command code: `variable`.

Category: Data.

## Authoring parameters

| Parameter | Selector | Declared options |
| --- | --- | --- |
| `id` | `variable` | — |
| `op` | `select` | `set`, `add`, `sub`, `mul`, `div`, `mod` |
| `src` | `select` | `const`, `text`, `bool`, `list`, `variable`, `random`, `script`, `signal` |
| `signalField` | `text` | — |
| `value` | `number` | — |
| `text` | `text` | — |
| `flag` | `select` | `true`, `false` |
| `list` | `text` | — |
| `id2` | `variable` | — |
| `min` | `number` | — |
| `max` | `number` | — |
| `expr` | `text` | — |

The table combines the original command matrix with inspected current registry additions. Parameters are not all visible simultaneously. Defaults not inspected are not inferred.

## Compilation

Instruction classes recorded by the matrix: `STATE`, `HALT`. This is not a fixed bytecode listing for every enclosing program.
