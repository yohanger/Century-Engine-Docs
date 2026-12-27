---
title: "Database battle"
sidebar_position: 87
---

Starts, advances or ends a battle with Database enemies. Between one and eight enemies are accepted, and only one battle can be active.

Command code: `databaseBattle`.

Category: Characters and inventory.

## Authoring parameters

| Parameter | Selector | Declared options |
| --- | --- | --- |
| `action` | `select` | `start`, `turn`, `end` |
| `enemies` | `list` | — |
| `encounter` | `bool` | — |
| `chance` | `number` | — |
| `wait` | `bool` | — |
| `victory` | `switch` | — |

The table combines the original command matrix with inspected current registry additions. Parameters are not all visible simultaneously. Defaults not inspected are not inferred.

## Compilation

Instruction classes recorded by the matrix: `HOST_CALL`, `HALT`. This is not a fixed bytecode listing for every enclosing program.

This instruction delegates the world operation to the engine host. A valid target or resource remains necessary when the command requires one.
