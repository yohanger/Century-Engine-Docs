---
title: "Teleport node"
sidebar_position: 43
---

Requests relocation to a referenced node or position, with optional yaw.

Command code: `teleport`.

Category: Movement.

## Authoring parameters

| Parameter | Selector | Declared options |
| --- | --- | --- |
| `target` | `node` | — |
| `mode` | `select` | `node`, `pos` |
| `node` | `node` | — |
| `pos` | `vec3` | — |
| `yaw` | `text` | — |

The table combines the original command matrix with inspected current registry additions. Parameters are not all visible simultaneously. Defaults not inspected are not inferred.

## Compilation

Instruction classes recorded by the matrix: `HOST_CALL`, `HALT`. This is not a fixed bytecode listing for every enclosing program.

This instruction delegates the world operation to the engine host. A valid target or resource remains necessary when the command requires one.
