---
title: "Get Database Record"
sidebar_position: 106
---

Returns a Database record or null when absent.

| Field | Value |
| --- | --- |
| Identifier | `database.record` |
| Category | Gameplay |
| Kind | `pure` |

## Input pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `kind` | `string` | `items` |
| `id` | `string` | `""` |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `record` | `json` | `null` |
