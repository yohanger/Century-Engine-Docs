---
title: "Item Count"
sidebar_position: 105
---

Queries the quantity of the specified item in the selected category.

| Field | Value |
| --- | --- |
| Identifier | `party.count` |
| Category | Gameplay |
| Kind | `pure` |

## Input pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `kind` | `string` | `items` |
| `item` | `string` | `""` |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `count` | `number` | `0` |
