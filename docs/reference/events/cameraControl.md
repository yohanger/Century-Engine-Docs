---
title: "Camera control"
sidebar_position: 58
---

Requests camera activation, change or release with a target policy and transition settings.

Command code: `cameraControl`.

Category: World.

## Authoring parameters

| Parameter | Selector | Declared options |
| --- | --- | --- |
| `action` | `select` | `activate`, `change`, `release` |
| `node` | `node` | — |
| `to` | `select` | `keep`, `base`, `camera3d`, `previous`, `pose` |
| `cameraId` | `node` | — |
| `seconds` | `number` | — |
| `ease` | `select` | `inOut`, `linear` |

The table combines the original command matrix with inspected current registry additions. Parameters are not all visible simultaneously. Defaults not inspected are not inferred.

## Compilation

Instruction classes recorded by the matrix: `HOST_CALL`, `HALT`. This is not a fixed bytecode listing for every enclosing program.

This instruction delegates the world operation to the engine host. A valid target or resource remains necessary when the command requires one.
