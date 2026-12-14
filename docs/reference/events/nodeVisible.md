---
title: "Show or hide node"
sidebar_position: 60
---

Requests a node visibility change; visibility is not the same responsibility as physical collision.

Command code: `nodeVisible`.

Category: World.

## Authoring parameters

| Parameter | Selector | Declared options |
| --- | --- | --- |
| `node` | `node` | — |
| `visible` | `bool` | — |

The table combines the original command matrix with inspected current registry additions. Parameters are not all visible simultaneously. Defaults not inspected are not inferred.

## Compilation

Instruction classes recorded by the matrix: `HOST_CALL`, `HALT`. This is not a fixed bytecode listing for every enclosing program.

This instruction delegates the world operation to the engine host. A valid target or resource remains necessary when the command requires one.
