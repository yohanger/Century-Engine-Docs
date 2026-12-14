---
title: "Play Animation"
sidebar_position: 90
---

Plays an animation on its owning Widget instance. An animation belonging to another instance is rejected.

| Field | Value |
| --- | --- |
| Identifier | `animation.target.play` |
| Category | Animation |
| Kind | `effect` |

## Input pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `in` | `exec` | — |
| `target` | `instance` | — |
| `animation` | `animation` | — |
| `loops` | `number` | `1` |
| `speed` | `number` | `1` |
| `reverse` | `boolean` | `false` |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `then` | `exec` | — |
