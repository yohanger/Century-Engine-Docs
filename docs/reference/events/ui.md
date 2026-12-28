---
title: "Show or close UI"
sidebar_position: 56
---

Creates, mounts, controls or destroys a Widget presentation; target and action determine the operation.

Command code: `ui`.

Category: Scene and interaction.

## Authoring parameters

| Parameter | Selector | Declared options |
| --- | --- | --- |
| `action` | `select` | `open`, `close`, `toggle`, `setVariable`, `playAnimation`, `stopAnimation`, `create`, `attach`, `detach`, `visible`, `setProperty`, `call`, `input`, `destroy` |
| `target` | `select` | `resource`, `configured`, `instance`, `variable`, `node` |
| `role` | `select` | `phone`, `inventory`, `pauseMenu`, `gameOver` |
| `ui` | `ui` | — |
| `targetInstance` | `text` | — |
| `targetVar` | `variable` | — |
| `widgetNode` | `node` | — |
| `entryId` | `text` | — |
| `scope` | `select` | `execution`, `session` |
| `out` | `variable` | — |
| `control` | `text` | — |
| `property` | `text` | — |
| `functionName` | `text` | — |
| `args` | `text` | — |
| `visible` | `bool` | — |
| `zOrder` | `number` | — |
| `variableName` | `text` | — |
| `value` | `text` | — |
| `animation` | `text` | — |
| `props` | `text` | — |
| `inputMode` | `select` | `game`, `ui`, `both` |
| `pause` | `bool` | — |
| `wait` | `bool` | — |

The table combines the original command matrix with inspected current registry additions. Parameters are not all visible simultaneously. Defaults not inspected are not inferred.

The current authoring registry defaults to `action: open`, `target: resource`, `role: phone`, `scope: execution`, `inputMode: both`, `pause: false` and `wait: false`. Configured targets select a GameManager role. Instance targets require an instance identity; node targets require a Widget node and entry ID. `args` is JSON array text for `call`; `value` is JSON text for `setProperty`/`setVariable`. `scope` distinguishes execution ownership from game-session ownership. The former matrix listed older canvas actions and a modal field; those are not current catalog entries. This table describes authoring metadata, not every legacy behavior. `inputMode` appears as **Mouse Cursor**: `game` shows no cursor and the player keeps playing; `ui` shows it and the player cannot move; `both` shows it and the player can move.

## Compilation

Instruction classes recorded by the matrix: `HOST_CALL`, `HALT`. This is not a fixed bytecode listing for every enclosing program.

This instruction delegates the world operation to the engine host. A valid target or resource remains necessary when the command requires one.
