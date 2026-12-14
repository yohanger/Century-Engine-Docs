---
title: "Movement route"
sidebar_position: 82
---

Requests a configured movement route for the selected target.

Command code: `moveRoute`.

Category: Movement.

## Authoring parameters

| Parameter | Selector | Declared options |
| --- | --- | --- |
| `target` | `select` | `this`, `source`, `node` |
| `node` | `node` | — |
| `route` | `route` | — |
| `wait` | `bool` | — |

The table combines the original command matrix with inspected current registry additions. Parameters are not all visible simultaneously. Defaults not inspected are not inferred.

## Compilation

Instruction classes recorded by the matrix: `HOST_CALL`, `HALT`. This is not a fixed bytecode listing for every enclosing program.

This instruction delegates the world operation to the engine host. A valid target or resource remains necessary when the command requires one.
