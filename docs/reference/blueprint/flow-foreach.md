---
title: "For Each"
sidebar_position: 5
---

Provides a loop body with an item and index and a completion output.

| Field | Value |
| --- | --- |
| Identifier | `flow.foreach` |
| Category | Flow |
| Kind | `foreach` |

## Input pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `in` | `exec` | — |
| `items` | `array` | `[]` |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `body` | `exec` | — |
| `completed` | `exec` | — |
| `item` | `json` | `null` |
| `index` | `number` | `0` |
