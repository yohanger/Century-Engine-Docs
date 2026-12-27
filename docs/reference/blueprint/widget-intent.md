---
title: "Emit Widget Intent"
sidebar_position: 139
---

Sends a named intent with data from the Widget to its owner.

| Field | Value |
| --- | --- |
| Identifier | `widget.intent` |
| Category | Widget |
| Kind | `effect` |

## Input pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `in` | `exec` | — |
| `name` | `string` | `""` |
| `value` | `json` | `null` |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `then` | `exec` | — |
