---
title: "Load game"
sidebar_position: 21
---

Requests loading a saved game from the configured slot source.

Command code: `loadGame`.

Category: Scene and interaction.

## Authoring parameters

| Parameter | Selector | Declared options |
| --- | --- | --- |
| `slotSrc` | `select` | `const`, `variable`, `last`, `auto` |
| `slot` | `number` | — |
| `slotVar` | `variable` | — |
| `ok` | `switch` | — |

The table combines the original command matrix with inspected current registry additions. Parameters are not all visible simultaneously. Defaults not inspected are not inferred.

## Compilation

Instruction classes recorded by the matrix: `HOST_CALL`, `HALT`. This is not a fixed bytecode listing for every enclosing program.

This instruction delegates the world operation to the engine host. A valid target or resource remains necessary when the command requires one.
