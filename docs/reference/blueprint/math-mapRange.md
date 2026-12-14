---
title: "Map Range"
sidebar_position: 33
---

Maps linearly between ranges without clamping; an empty input range raises an error.

| Field | Value |
| --- | --- |
| Identifier | `math.mapRange` |
| Category | Math |
| Kind | `pure` |

## Input pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `value` | `number` | `0` |
| `inMin` | `number` | `0` |
| `inMax` | `number` | `1` |
| `outMin` | `number` | `0` |
| `outMax` | `number` | `1` |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `result` | `number` | `0` |
