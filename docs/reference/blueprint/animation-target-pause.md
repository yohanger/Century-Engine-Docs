---
title: "Pause Animation"
sidebar_position: 91
---

Changes pause state of the selected animation on the owning instance.

| Field | Value |
| --- | --- |
| Identifier | `animation.target.pause` |
| Category | Animation |
| Kind | `effect` |

## Input pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `in` | `exec` | — |
| `target` | `instance` | — |
| `animation` | `animation` | — |
| `paused` | `boolean` | `true` |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `then` | `exec` | — |
