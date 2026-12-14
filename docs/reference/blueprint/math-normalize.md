---
title: "Normalize Range"
sidebar_position: 32
---

Computes (value − min) / (max − min). A zero-length range raises an error; no clamp is applied.

| Field | Value |
| --- | --- |
| Identifier | `math.normalize` |
| Category | Math |
| Kind | `pure` |

## Input pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `value` | `number` | `0` |
| `min` | `number` | `0` |
| `max` | `number` | `1` |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `result` | `number` | `0` |
