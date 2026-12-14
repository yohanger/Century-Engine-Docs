---
title: "Modify Input Map"
sidebar_position: 6
---

Enables, disables, binds, rebinds or resets an input action.

Command code: `inputAction`.

Category: Flow.

## Authoring parameters

| Parameter | Selector | Declared options |
| --- | --- | --- |
| `action` | `action` | — |
| `op` | `select` | `disable`, `enable`, `bind`, `rebind`, `reset` |
| `key` | `key` | — |

The table combines the original command matrix with inspected current registry additions. Parameters are not all visible simultaneously. Defaults not inspected are not inferred.

## Compilation

Instruction classes recorded by the matrix: `HOST_CALL`, `HALT`. This is not a fixed bytecode listing for every enclosing program.

This instruction delegates the world operation to the engine host. A valid target or resource remains necessary when the command requires one.
