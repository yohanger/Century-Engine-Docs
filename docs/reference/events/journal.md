---
title: "Quests and documents"
sidebar_position: 41
---

Modifies quest progression or lore collection through the journal system.

Command code: `journal`.

Category: Characters and inventory.

## Authoring parameters

| Parameter | Selector | Declared options |
| --- | --- | --- |
| `kind` | `select` | `quest`, `lore` |
| `quest` | `ref` | — |
| `qa` | `select` | `start`, `objective`, `complete`, `fail`, `reset` |
| `obj` | `number` | — |
| `lore` | `ref` | — |
| `la` | `select` | `collect`, `remove` |
| `msg` | `bool` | — |

The table combines the original command matrix with inspected current registry additions. Parameters are not all visible simultaneously. Defaults not inspected are not inferred.

## Compilation

Instruction classes recorded by the matrix: `HOST_CALL`, `HALT`. This is not a fixed bytecode listing for every enclosing program.

This instruction delegates the world operation to the engine host. A valid target or resource remains necessary when the command requires one.
