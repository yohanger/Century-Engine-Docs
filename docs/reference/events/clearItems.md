---
title: "Clear inventory"
sidebar_position: 27
---

Clears the configured inventory category.

Command code: `clearItems`.

Category: Characters and inventory.

## Authoring parameters

| Parameter | Selector | Declared options |
| --- | --- | --- |
| `kind` | `select` | `all`, `items`, `weapons`, `armors` |

The table combines the original command matrix with inspected current registry additions. Parameters are not all visible simultaneously. Defaults not inspected are not inferred.

## Compilation

Instruction classes recorded by the matrix: `HOST_CALL`, `HALT`. This is not a fixed bytecode listing for every enclosing program.

This instruction delegates the world operation to the engine host. A valid target or resource remains necessary when the command requires one.
