---
title: "Emit Signal"
sidebar_position: 97
---

Emits a game signal and waits for the host emission operation.

| Field | Value |
| --- | --- |
| Identifier | `signal.emit` |
| Category | Signal |
| Kind | `latent` |

## Input pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `in` | `exec` | — |
| `name` | `string` | `""` |
| `data` | `json` | `null` |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `then` | `exec` | — |
