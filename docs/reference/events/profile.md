---
title: "Post-process profile"
sidebar_position: 83
---

Requests a profile transition with configured timing.

Command code: `profile`.

Category: World.

## Authoring parameters

| Parameter | Selector | Declared options |
| --- | --- | --- |
| `profile` | `profile` | — |
| `seconds` | `number` | — |
| `wait` | `bool` | — |

The table combines the original command matrix with inspected current registry additions. Parameters are not all visible simultaneously. Defaults not inspected are not inferred.

## Compilation

Instruction classes recorded by the matrix: `HOST_CALL`, `HALT`. This is not a fixed bytecode listing for every enclosing program.

This instruction delegates the world operation to the engine host. A valid target or resource remains necessary when the command requires one.
