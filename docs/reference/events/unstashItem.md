---
title: "Restore stashed item"
sidebar_position: 47
---

Requests restoration of a stashed object to the hand or world.

Command code: `unstashItem`.

Category: Scene and interaction.

## Authoring parameters

| Parameter | Selector | Declared options |
| --- | --- | --- |
| `rig` | `node` | — |
| `src` | `select` | `variable`, `node` |
| `var` | `variable` | — |
| `node` | `node` | — |
| `to` | `select` | `hand`, `world` |
| `slot` | `slot` | — |
| `where` | `select` | `ground`, `pos` |
| `pos` | `vec3` | — |
| `clear` | `bool` | — |
| `okSw` | `switch` | — |

The table combines the original command matrix with inspected current registry additions. Parameters are not all visible simultaneously. Defaults not inspected are not inferred.

## Compilation

Instruction classes recorded by the matrix: `HOST_CALL`, `HALT`. This is not a fixed bytecode listing for every enclosing program.

This instruction delegates the world operation to the engine host. A valid target or resource remains necessary when the command requires one.
