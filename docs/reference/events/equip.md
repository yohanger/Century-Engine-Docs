---
title: "Change equipment"
sidebar_position: 31
---

Changes the equipment of an actor in the selected equipment slot.

Command code: `equip`.

Category: Characters and inventory.

## Authoring parameters

| Parameter | Selector | Declared options |
| --- | --- | --- |
| `actor` | `ref` | — |
| `slot` | `ref` | — |
| `item` | `equipitem` | — |

The table combines the original command matrix with inspected current registry additions. Parameters are not all visible simultaneously. Defaults not inspected are not inferred.

## Compilation

Instruction classes recorded by the matrix: `HOST_CALL`, `HALT`. This is not a fixed bytecode listing for every enclosing program.

This instruction delegates the world operation to the engine host. A valid target or resource remains necessary when the command requires one.
