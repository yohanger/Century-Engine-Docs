---
title: "Display choices"
sidebar_position: 3
---

Presents options and selects a configured branch; cancellation has its own selector.

Command code: `choices`.

Category: Messages.

## Authoring parameters

| Parameter | Selector | Declared options |
| --- | --- | --- |
| `widget` | `ui` | — |
| `options` | `stringlist` | — |
| `cancel` | `select` | `-1`, `0`, `1`, `2`, `3` |
| `prompt` | `text` | — |
| `enter` | `select` | (empty), `none`, `fade`, `rise`, `pop`, `slide` |
| `exit` | `select` | (empty), `none`, `fade`, `sink`, `shrink`, `slide` |
| `animTime` | `number` | — |

The table combines the original command matrix with inspected current registry additions. Parameters are not all visible simultaneously. Defaults not inspected are not inferred.

The optional `widget` selector chooses the choices presentation. The host rejects a second active dialogue/choices request rather than silently replacing it.

## Compilation

Instruction classes recorded by the matrix: `SELECT`, `JUMP`, `HALT`. This is not a fixed bytecode listing for every enclosing program.
