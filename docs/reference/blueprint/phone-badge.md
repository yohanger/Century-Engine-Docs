---
title: "Set App Badge"
sidebar_position: 158
---

Sets the number on an app icon; 0 removes it.

| Field | Value |
| --- | --- |
| Identifier | `phone.badge` |
| Category | Phone |
| Kind | `effect` |

## Input pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `in` | `exec` | — |
| `app` | `string` | `""` |
| `count` | `number` | `0` |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `then` | `exec` | — |
