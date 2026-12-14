---
title: "Control light"
sidebar_position: 79
---

Requests light changes using node or tag selection and optional color, energy or range settings.

Command code: `light`.

Category: World.

## Authoring parameters

| Parameter | Selector | Declared options |
| --- | --- | --- |
| `node` | `node` | — |
| `tag` | `text` | — |
| `state` | `select` | `keep`, `on`, `off`, `toggle` |
| `setColor` | `bool` | — |
| `color` | `color` | — |
| `setEnergy` | `bool` | — |
| `energy` | `number` | — |
| `setRange` | `bool` | — |
| `range` | `number` | — |
| `seconds` | `number` | — |
| `wait` | `bool` | — |

The table combines the original command matrix with inspected current registry additions. Parameters are not all visible simultaneously. Defaults not inspected are not inferred.

## Compilation

Instruction classes recorded by the matrix: `HOST_CALL`, `HALT`. This is not a fixed bytecode listing for every enclosing program.

This instruction delegates the world operation to the engine host. A valid target or resource remains necessary when the command requires one.
