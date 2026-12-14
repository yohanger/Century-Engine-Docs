---
title: "Cross Fade State"
sidebar_position: 71
---

Requests transition to an animation state with a fade duration.

Command code: `crossFadeAnimationState`.

Category: Animation.

## Authoring parameters

| Parameter | Selector | Declared options |
| --- | --- | --- |
| `node` | `node` | — |
| `tree` | `animationTreeTarget` | — |
| `blendTreeResource` | `animationTreeResource` | — |
| `internal` | `animationTreeInternal` | — |
| `state` | `animationTreeState` | — |
| `fade` | `number` | — |

The table combines the original command matrix with inspected current registry additions. Parameters are not all visible simultaneously. Defaults not inspected are not inferred.

## Compilation

Instruction classes recorded by the matrix: `HOST_CALL`, `HALT`. This is not a fixed bytecode listing for every enclosing program.

This instruction delegates the world operation to the engine host. A valid target or resource remains necessary when the command requires one.
