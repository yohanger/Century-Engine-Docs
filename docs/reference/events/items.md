---
title: "Change inventory"
sidebar_position: 26
---

Modifies the inventory quantity of an item, weapon or armor using the selected source.

Command code: `items`.

Category: Characters and inventory.

## Authoring parameters

| Parameter | Selector | Declared options |
| --- | --- | --- |
| `kind` | `select` | `items`, `weapons`, `armors` |
| `item` | `ref` | — |
| `weapon` | `ref` | — |
| `armor` | `ref` | — |
| `op` | `select` | `add`, `sub`, `set`, `all` |
| `nsrc` | `select` | `const`, `variable` |
| `n` | `number` | — |
| `nvar` | `variable` | — |
| `msg` | `bool` | — |

The table combines the original command matrix with inspected current registry additions. Parameters are not all visible simultaneously. Defaults not inspected are not inferred.

## Compilation

Instruction classes recorded by the matrix: `HOST_CALL`, `HALT`. This is not a fixed bytecode listing for every enclosing program.

This instruction delegates the world operation to the engine host. A valid target or resource remains necessary when the command requires one.
