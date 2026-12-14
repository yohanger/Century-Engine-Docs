---
title: "Audio group volume"
sidebar_position: 51
---

Changes audio group volume or mute state using the selected timing.

Command code: `audioGroup`.

Category: Audio.

## Authoring parameters

| Parameter | Selector | Declared options |
| --- | --- | --- |
| `group` | `audiogroup` | — |
| `volume` | `number` | — |
| `seconds` | `number` | — |
| `mute` | `select` | `keep`, `on`, `off` |
| `wait` | `bool` | — |

The table combines the original command matrix with inspected current registry additions. Parameters are not all visible simultaneously. Defaults not inspected are not inferred.

## Compilation

Instruction classes recorded by the matrix: `HOST_CALL`, `HALT`. This is not a fixed bytecode listing for every enclosing program.

This instruction delegates the world operation to the engine host. A valid target or resource remains necessary when the command requires one.
