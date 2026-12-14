---
title: "Change scene"
sidebar_position: 48
---

Requests a scene transition with a destination and fade configuration.

Command code: `scene`.

Category: Scene and interaction.

## Authoring parameters

| Parameter | Selector | Declared options |
| --- | --- | --- |
| `scene` | `scene` | — |
| `target` | `text` | — |
| `where` | `select` | `none`, `spawn`, `pos` |
| `tag` | `text` | — |
| `pos` | `vec3` | — |
| `yaw` | `text` | — |
| `fadeOut` | `number` | — |
| `fadeIn` | `number` | — |
| `color` | `color` | — |

The table combines the original command matrix with inspected current registry additions. Parameters are not all visible simultaneously. Defaults not inspected are not inferred.

## Compilation

Instruction classes recorded by the matrix: `HOST_CALL`, `HALT`. This is not a fixed bytecode listing for every enclosing program.

This instruction delegates the world operation to the engine host. A valid target or resource remains necessary when the command requires one.
