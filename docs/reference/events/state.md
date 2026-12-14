---
title: "Change state"
sidebar_position: 34
---

Adds or removes a state from an actor.

Command code: `state`.

Category: Characters and inventory.

## Authoring parameters

| Parameter | Selector | Declared options |
| --- | --- | --- |
| `actor` | `ref` | — |
| `action` | `select` | `add`, `remove` |
| `state` | `ref` | — |

The table combines the original command matrix with inspected current registry additions. Parameters are not all visible simultaneously. Defaults not inspected are not inferred.

## Compilation

Instruction classes recorded by the matrix: `HOST_CALL`, `HALT`. This is not a fixed bytecode listing for every enclosing program.

This instruction delegates the world operation to the engine host. A valid target or resource remains necessary when the command requires one.
