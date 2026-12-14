---
title: "Play sound"
sidebar_position: 49
---

Requests playback of an audio clip using the selected group, pitch and volume.

Command code: `sound`.

Category: Audio.

## Authoring parameters

| Parameter | Selector | Declared options |
| --- | --- | --- |
| `clip` | `audio` | — |
| `group` | `audiogroup` | — |
| `volume` | `number` | — |
| `pitch` | `number` | — |
| `loop` | `bool` | — |
| `wait` | `bool` | — |

The table combines the original command matrix with inspected current registry additions. Parameters are not all visible simultaneously. Defaults not inspected are not inferred.

## Compilation

Instruction classes recorded by the matrix: `HOST_CALL`, `HALT`. This is not a fixed bytecode listing for every enclosing program.

This instruction delegates the world operation to the engine host. A valid target or resource remains necessary when the command requires one.
