---
title: "Release from view model"
sidebar_position: 45
---

Releases a node or slot content by dropping or throwing to a configured destination.

Command code: `viewModelRelease`.

Category: Scene and interaction.

## Authoring parameters

| Parameter | Selector | Declared options |
| --- | --- | --- |
| `rig` | `node` | — |
| `what` | `select` | `node`, `slot`, `all` |
| `node` | `node` | — |
| `slot` | `slot` | — |
| `how` | `select` | `drop`, `throw` |
| `speed` | `number` | — |
| `where` | `select` | `ground`, `pos` |
| `pos` | `vec3` | — |
| `seconds` | `number` | — |
| `wait` | `bool` | — |

The table combines the original command matrix with inspected current registry additions. Parameters are not all visible simultaneously. Defaults not inspected are not inferred.

## Compilation

Instruction classes recorded by the matrix: `HOST_CALL`, `HALT`. This is not a fixed bytecode listing for every enclosing program.

This instruction delegates the world operation to the engine host. A valid target or resource remains necessary when the command requires one.
