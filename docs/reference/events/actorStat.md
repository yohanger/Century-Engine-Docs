---
title: "Change actor stat"
sidebar_position: 29
---

Changes an actor's HP or MP using the selected operation.

Command code: `actorStat`.

Category: Characters and inventory.

## Authoring parameters

| Parameter | Selector | Declared options |
| --- | --- | --- |
| `actor` | `ref` | — |
| `stat` | `select` | `hp`, `mp` |
| `op` | `select` | `add`, `sub`, `full` |
| `n` | `number` | — |

The table combines the original command matrix with inspected current registry additions. Parameters are not all visible simultaneously. Defaults not inspected are not inferred.

## Compilation

Instruction classes recorded by the matrix: `HOST_CALL`, `HALT`. This is not a fixed bytecode listing for every enclosing program.

This instruction delegates the world operation to the engine host. A valid target or resource remains necessary when the command requires one.
