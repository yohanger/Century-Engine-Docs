---
title: "3D Database item"
sidebar_position: 36
---

Requests pickup, use, store or take operations for a configured 3D object and item record.

Command code: `item3D`.

Category: Characters and inventory.

## Authoring parameters

| Parameter | Selector | Declared options |
| --- | --- | --- |
| `rig` | `node` | — |
| `action` | `select` | `pickup`, `use`, `store`, `take` |
| `node` | `node` | — |
| `item` | `ref` | — |
| `slot` | `slot` | — |
| `target` | `ref` | — |
| `msg` | `bool` | — |

The table combines the original command matrix with inspected current registry additions. Parameters are not all visible simultaneously. Defaults not inspected are not inferred.

## Compilation

Instruction classes recorded by the matrix: `HOST_CALL`, `HALT`. This is not a fixed bytecode listing for every enclosing program.

This instruction delegates the world operation to the engine host. A valid target or resource remains necessary when the command requires one.
