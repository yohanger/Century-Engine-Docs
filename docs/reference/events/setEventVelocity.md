---
title: "Set event velocity"
sidebar_position: 81
---

Requests event velocity in local or world space with duration and easing configuration.

Command code: `setEventVelocity`.

Category: Movement.

## Authoring parameters

| Parameter | Selector | Declared options |
| --- | --- | --- |
| `target` | `select` | `this`, `source`, `node` |
| `node` | `node` | — |
| `space` | `select` | `local`, `world` |
| `velocity` | `vec3` | — |
| `seconds` | `number` | — |
| `ease` | `select` | `linear`, `in`, `out`, `inOut` |
| `wait` | `bool` | — |

The table combines the original command matrix with inspected current registry additions. Parameters are not all visible simultaneously. Defaults not inspected are not inferred.

## Compilation

Instruction classes recorded by the matrix: `HOST_CALL`, `HALT`. This is not a fixed bytecode listing for every enclosing program.

This instruction delegates the world operation to the engine host. A valid target or resource remains necessary when the command requires one.
