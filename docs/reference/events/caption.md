---
title: "Subtitle"
sidebar_position: 53
---

Displays a subtitle with timing, position and transition options.

Command code: `caption`.

Category: Messages.

## Authoring parameters

| Parameter | Selector | Declared options |
| --- | --- | --- |
| `text` | `textarea` | — |
| `seconds` | `number` | — |
| `pos` | `select` | `bottom`, `center`, `top` |
| `wait` | `bool` | — |
| `enter` | `select` | (empty), `none`, `fade`, `rise`, `pop`, `slide` |
| `exit` | `select` | (empty), `none`, `fade`, `sink`, `shrink`, `slide` |
| `animTime` | `number` | — |

The table combines the original command matrix with inspected current registry additions. Parameters are not all visible simultaneously. Defaults not inspected are not inferred.

## Compilation

Instruction classes recorded by the matrix: `HOST_CALL`, `HALT`. This is not a fixed bytecode listing for every enclosing program.

This instruction delegates the world operation to the engine host. A valid target or resource remains necessary when the command requires one.
