---
title: "Change gold"
sidebar_position: 25
---

Changes the party's gold amount by the selected operation.

Command code: `gold`.

Category: Characters and inventory.

## Authoring parameters

| Parameter | Selector | Declared options |
| --- | --- | --- |
| `op` | `select` | `add`, `sub`, `set` |
| `n` | `number` | — |

The table combines the original command matrix with inspected current registry additions. Parameters are not all visible simultaneously. Defaults not inspected are not inferred.

## Compilation

Instruction classes recorded by the matrix: `HOST_CALL`, `HALT`. This is not a fixed bytecode listing for every enclosing program.

This instruction delegates the world operation to the engine host. A valid target or resource remains necessary when the command requires one.
