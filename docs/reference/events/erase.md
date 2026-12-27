---
title: "Erase this event"
sidebar_position: 84
---

Requests erasure of the currently executing event, or of another one selected in `node`.

Command code: `erase`.

Category: World.

## Authoring parameters

| Parameter | Selector | Declared options |
| --- | --- | --- |
| `node` | `node` | — |

The table combines the original command matrix with inspected current registry additions. Parameters are not all visible simultaneously. Defaults not inspected are not inferred.

## Compilation

Instruction classes recorded by the matrix: `HOST_CALL`, `HALT`. This is not a fixed bytecode listing for every enclosing program.

This instruction delegates the world operation to the engine host. A valid target or resource remains necessary when the command requires one.
