---
title: "Complete Widget Request"
sidebar_position: 138
---

Closes the Widget and returns the value to whoever is waiting for it.

| Field | Value |
| --- | --- |
| Identifier | `widget.complete` |
| Category | Widget |
| Kind | `effect` |

## Input pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `in` | `exec` | — |
| `value` | `json` | `null` |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `then` | `exec` | — |
