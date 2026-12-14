---
title: "Condición (Si…)"
sidebar_position: 7
---

Evalúa una condición y dirige la ejecución a su rama configurada. La visibilidad de parámetros depende del tipo de condición.

Código: `if`.

Categoría: Flujo.

## Parámetros de autoría

| Parámetro | Selector | Opciones declaradas |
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

La tabla combina la matriz original con incorporaciones del registro actual inspeccionadas. No todos los parámetros son visibles simultáneamente. No se infieren valores iniciales no inspeccionados.

## Compilación

Clases de instrucciones registradas por la matriz: `BRANCH`, `JUMP`, `HALT`. No es un listado fijo de bytecode para cualquier programa que lo contenga.
