---
title: "Delete save"
sidebar_position: 22
---

Requests deletion of the selected saved-game slot.

Command code: `deleteSave`.

Category: Scene and interaction.

## Authoring parameters

| Parameter | Selector | Declared options |
| --- | --- | --- |
| `slotSrc` | `select` | `const`, `variable`, `last`, `auto` |
| `slot` | `number` | — |
| `slotVar` | `variable` | — |

The table combines the original command matrix with inspected current registry additions. Parameters are not all visible simultaneously. Defaults not inspected are not inferred.

## Compilation

Instruction classes recorded by the matrix: `HOST_CALL`, `HALT`. This is not a fixed bytecode listing for every enclosing program.

This instruction delegates the world operation to the engine host. A valid target or resource remains necessary when the command requires one.
