---
title: "Call Common Event"
sidebar_position: 107
---

Invokes a common event through the host, passing the execution cancellation signal and waiting for the call.

| Field | Value |
| --- | --- |
| Identifier | `game.common` |
| Category | Gameplay |
| Kind | `latent` |

## Input pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `in` | `exec` | — |
| `event` | `string` | `""` |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `then` | `exec` | — |
