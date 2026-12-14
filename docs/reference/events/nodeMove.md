---
title: "Move node"
sidebar_position: 80
---

Requests node movement to a position, relative or absolute, with duration and waiting options.

Command code: `nodeMove`.

Category: Movement.

## Authoring parameters

| Parameter | Selector | Declared options |
| --- | --- | --- |
| `node` | `node` | — |
| `rel` | `bool` | — |
| `pos` | `vec3` | — |
| `seconds` | `number` | — |
| `wait` | `bool` | — |

The table combines the original command matrix with inspected current registry additions. Parameters are not all visible simultaneously. Defaults not inspected are not inferred.

## Compilation

Instruction classes recorded by the matrix: `HOST_CALL`, `HALT`. This is not a fixed bytecode listing for every enclosing program.

This instruction delegates the world operation to the engine host. A valid target or resource remains necessary when the command requires one.
