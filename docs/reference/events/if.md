---
title: "If condition"
sidebar_position: 7
---

Evaluates a condition and directs execution to its configured branch. Parameter visibility depends on the condition kind.

Command code: `if`.

Category: Flow.

## Authoring parameters

| Parameter | Selector | Declared options |
| --- | --- | --- |
| `kind` | `select` | `switch`, `variable`, `self`, `gold`, `item`, `actor`, `skill`, `quest`, `held`, `save`, `animating`, `input`, `script` |
| `node` | `node` | — |
| `clip` | `animation` | — |
| `sq` | `select` | `exists`, `any`, `canSave` |
| `slotSrc` | `select` | `const`, `variable`, `last`, `auto` |
| `slot` | `number` | — |
| `slotVar` | `variable` | — |
| `what` | `select` | `node`, `slotFull`, `slotEmpty`, `any`, `none` |
| `node` | `node` | — |
| `slot` | `slot` | — |
| `action` | `action` | — |
| `state` | `select` | `held`, `pressed`, `released` |
| `id` | `switch` | — |
| `on` | `select` | `true`, `false` |
| `vid` | `variable` | — |
| `op` | `select` | `>=`, `>`, `==`, `<=`, `<`, `!=`, `has`, `nhas` |
| `src` | `select` | `const`, `text`, `variable` |
| `value` | `number` | — |
| `text` | `text` | — |
| `vid2` | `variable` | — |
| `ch` | `selfswitch` | — |
| `op2` | `select` | `>=`, `>`, `==`, `<=`, `<`, `!=` |
| `n` | `number` | — |
| `item` | `ref` | — |
| `actor` | `ref` | — |
| `skill` | `ref` | — |
| `quest` | `ref` | — |
| `qs` | `select` | `none`, `active`, `done`, `failed` |
| `expr` | `text` | — |
| `hasElse` | `bool` | — |

The table combines the original command matrix with inspected current registry additions. Parameters are not all visible simultaneously. Defaults not inspected are not inferred.

## Compilation

Instruction classes recorded by the matrix: `BRANCH`, `JUMP`, `HALT`. This is not a fixed bytecode listing for every enclosing program.
