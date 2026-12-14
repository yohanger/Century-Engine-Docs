---
title: "Stash item"
sidebar_position: 46
---

Requests storage of a held or referenced object using an output variable and result switch.

Command code: `stashItem`.

Category: Scene and interaction.

## Authoring parameters

| Parameter | Selector | Declared options |
| --- | --- | --- |
| `rig` | `node` | — |
| `what` | `select` | `hand`, `node` |
| `slot` | `slot` | — |
| `node` | `node` | — |
| `out` | `variable` | — |
| `okSw` | `switch` | — |

The table combines the original command matrix with inspected current registry additions. Parameters are not all visible simultaneously. Defaults not inspected are not inferred.

## Compilation

Instruction classes recorded by the matrix: `HOST_CALL`, `HALT`. This is not a fixed bytecode listing for every enclosing program.

This instruction delegates the world operation to the engine host. A valid target or resource remains necessary when the command requires one.
