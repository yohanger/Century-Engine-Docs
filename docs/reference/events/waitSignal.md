---
title: "Wait for signal"
sidebar_position: 18
---

Waits for a named signal with timeout and optional outputs or flow branches.

Command code: `waitSignal`.

Category: Advanced.

## Authoring parameters

| Parameter | Selector | Declared options |
| --- | --- | --- |
| `targetSource` | `select` | `global`, `instance`, `variable` |
| `targetInstance` | `text` | — |
| `targetVar` | `variable` | — |
| `flow` | `bool` | — |
| `name` | `signal` | — |
| `timeout` | `number` | — |
| `out` | `variable` | — |
| `okSw` | `switch` | — |

The table combines the original command matrix with inspected current registry additions. Parameters are not all visible simultaneously. Defaults not inspected are not inferred.

`targetSource` defaults to `global`; directed targets use instance or variable. New commands default to `flow: true` and have received/timeout branches. A timeout of zero waits without a deadline; older commands without flow keep the linear mode.

## Compilation

Instruction classes recorded by the matrix: `SELECT`, `RESTORE`, `JUMP`, `HALT`. This is not a fixed bytecode listing for every enclosing program.
