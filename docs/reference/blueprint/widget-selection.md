---
title: "Move List Selection"
sidebar_position: 140
---

Moves an index through a list and wraps around. An empty list returns -1.

| Field | Value |
| --- | --- |
| Identifier | `widget.selection` |
| Category | Widget |
| Kind | `pure` |

## Input pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `items` | `array` | `[]` |
| `index` | `number` | `0` |
| `step` | `number` | `0` |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `index` | `number` | `0` |
