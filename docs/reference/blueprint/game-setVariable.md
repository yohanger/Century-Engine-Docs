---
title: "Set Game Variable"
sidebar_position: 102
---

Writes a game variable through the host.

| Field | Value |
| --- | --- |
| Identifier | `game.setVariable` |
| Category | Gameplay |
| Kind | `effect` |

## Input pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `in` | `exec` | — |
| `key` | `string` | `""` |
| `value` | `json` | `null` |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `then` | `exec` | — |
