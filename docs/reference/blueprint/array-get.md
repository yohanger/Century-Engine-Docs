---
title: "Get Item"
sidebar_position: 56
---

Returns a copy of the indexed item. The index must be an integer from zero through length minus one.

| Field | Value |
| --- | --- |
| Identifier | `array.get` |
| Category | Collections |
| Kind | `pure` |

## Input pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `items` | `array` | `[]` |
| `index` | `number` | `0` |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `value` | `json` | `null` |
