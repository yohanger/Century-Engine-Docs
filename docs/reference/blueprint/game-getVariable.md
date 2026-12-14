---
title: "Get Game Variable"
sidebar_position: 101
---

Reads a game variable by key, returning null for a nullish result.

| Field | Value |
| --- | --- |
| Identifier | `game.getVariable` |
| Category | Gameplay |
| Kind | `pure` |

## Input pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `key` | `string` | `""` |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `value` | `json` | `null` |
