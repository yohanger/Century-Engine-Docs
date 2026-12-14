---
title: "Emit signal"
sidebar_position: 17
---

Emits a named signal, optionally supplying data from a configured source.

Command code: `signal`.

Category: Advanced.

## Authoring parameters

| Parameter | Selector | Declared options |
| --- | --- | --- |
| `targetSource` | `select` | `global`, `instance`, `variable` |
| `targetInstance` | `text` | — |
| `targetVar` | `variable` | — |
| `name` | `signal` | — |
| `dataSrc` | `select` | `none`, `number`, `text`, `variable`, `received` |
| `value` | `number` | — |
| `text` | `text` | — |
| `dataVar` | `variable` | — |
| `wait` | `bool` | — |

The table combines the original command matrix with inspected current registry additions. Parameters are not all visible simultaneously. Defaults not inspected are not inferred.

`targetSource` defaults to `global`. For `instance`, enter the target instance identity; for `variable`, choose the variable holding that identity. Emission announces data; it does not execute an unrelated native operation. `wait` defaults to false.

## Compilation

Instruction classes recorded by the matrix: `STATE`, `HALT`. This is not a fixed bytecode listing for every enclosing program.
