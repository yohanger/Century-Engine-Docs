---
title: "Play timeline"
sidebar_position: 57
---

Requests timeline playback at the configured speed and starting position, optionally waiting.

Command code: `timeline`.

Category: Animation.

## Authoring parameters

| Parameter | Selector | Declared options |
| --- | --- | --- |
| `timeline` | `timeline` | — |
| `wait` | `bool` | — |
| `speed` | `number` | — |
| `from` | `number` | — |

The table combines the original command matrix with inspected current registry additions. Parameters are not all visible simultaneously. Defaults not inspected are not inferred.

`wait` defaults to true, `speed` to 1 (0.1–8), and `from` to 0 seconds. Waiting is useful when later event commands must follow playback. Do not assume natural completion if a timeline can be stopped or skipped.

## Compilation

Instruction classes recorded by the matrix: `HOST_CALL`, `HALT`. This is not a fixed bytecode listing for every enclosing program.

This instruction delegates the world operation to the engine host. A valid target or resource remains necessary when the command requires one.
