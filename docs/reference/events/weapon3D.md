---
title: "Equipped 3D weapon"
sidebar_position: 32
---

Requests an equip, use or unequip action involving a 3D weapon and configured rig or target.

Command code: `weapon3D`.

Category: Characters and inventory.

## Authoring parameters

| Parameter | Selector | Declared options |
| --- | --- | --- |
| `rig` | `node` | — |
| `action` | `select` | `equip`, `use`, `unequip` |
| `actor` | `ref` | — |
| `node` | `node` | — |
| `slot` | `slot` | — |
| `targetType` | `select` | `default`, `actor`, `enemy` |
| `targetActor` | `ref` | — |
| `targetEnemy` | `ref` | — |
| `msg` | `bool` | — |

The table combines the original command matrix with inspected current registry additions. Parameters are not all visible simultaneously. Defaults not inspected are not inferred.

## Compilation

Instruction classes recorded by the matrix: `HOST_CALL`, `HALT`. This is not a fixed bytecode listing for every enclosing program.

This instruction delegates the world operation to the engine host. A valid target or resource remains necessary when the command requires one.
