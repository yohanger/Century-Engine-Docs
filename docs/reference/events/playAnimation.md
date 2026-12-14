---
title: "Play animation"
sidebar_position: 62
---

Requests clip playback with looping, speed, fades, layer and optional waiting.

Command code: `playAnimation`.

Category: Animation.

## Authoring parameters

| Parameter | Selector | Declared options |
| --- | --- | --- |
| `node` | `node` | — |
| `clip` | `animation` | — |
| `loop` | `select` | `clip`, `yes`, `no` |
| `speed` | `number` | — |
| `fade` | `number` | — |
| `from` | `number` | — |
| `layer` | `text` | — |
| `mask` | `text` | — |
| `weight` | `number` | — |
| `wait` | `bool` | — |

The table combines the original command matrix with inspected current registry additions. Parameters are not all visible simultaneously. Defaults not inspected are not inferred.

## Compilation

Instruction classes recorded by the matrix: `HOST_CALL`, `HALT`. This is not a fixed bytecode listing for every enclosing program.

This instruction delegates the world operation to the engine host. A valid target or resource remains necessary when the command requires one.
