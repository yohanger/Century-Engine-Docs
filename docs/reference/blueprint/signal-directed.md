---
title: "Emit to Widget"
sidebar_position: 98
---

Sends a directed signal to the resolved Widget instance.

| Field | Value |
| --- | --- |
| Identifier | `signal.directed` |
| Category | Signal |
| Kind | `latent` |

## Input pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `in` | `exec` | — |
| `target` | `instance` | — |
| `name` | `string` | `""` |
| `data` | `json` | `null` |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `then` | `exec` | — |
