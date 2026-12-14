---
title: "Get Field"
sidebar_position: 62
---

Returns a copy of an own field or null if absent. __proto__, constructor and prototype are rejected.

| Field | Value |
| --- | --- |
| Identifier | `object.get` |
| Category | Structures |
| Kind | `pure` |

## Input pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `object` | `object` | `{}` |
| `key` | `string` | `""` |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `value` | `json` | `null` |
