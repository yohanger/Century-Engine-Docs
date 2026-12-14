---
title: "Seek Animation"
sidebar_position: 93
---

Seeks the animation on the owning instance to the specified seconds.

| Field | Value |
| --- | --- |
| Identifier | `animation.target.seek` |
| Category | Animation |
| Kind | `effect` |

## Input pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `in` | `exec` | — |
| `target` | `instance` | — |
| `animation` | `animation` | — |
| `seconds` | `number` | `0` |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `then` | `exec` | — |
