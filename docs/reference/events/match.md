---
title: "Match cases"
sidebar_position: 8
---

Selects a case according to the configured value source, with optional default branch.

Command code: `match`.

Category: Flow.

## Authoring parameters

| Parameter | Selector | Declared options |
| --- | --- | --- |
| `src` | `select` | `variable`, `number`, `text`, `bool`, `signal`, `script` |
| `variable` | `variable` | — |
| `value` | `number` | — |
| `text` | `text` | — |
| `flag` | `select` | `true`, `false` |
| `signalField` | `text` | — |
| `expr` | `text` | — |
| `cases` | `matchcases` | — |
| `hasDefault` | `bool` | — |

The table combines the original command matrix with inspected current registry additions. Parameters are not all visible simultaneously. Defaults not inspected are not inferred.

## Compilation

Instruction classes recorded by the matrix: `SELECT`, `JUMP`, `HALT`. This is not a fixed bytecode listing for every enclosing program.
