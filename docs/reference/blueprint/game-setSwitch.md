---
title: "Set Switch"
sidebar_position: 100
---

Writes a game switch by key.

| Field | Value |
| --- | --- |
| Identifier | `game.setSwitch` |
| Category | Gameplay |
| Kind | `effect` |

## Input pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `in` | `exec` | — |
| `key` | `string` | `""` |
| `value` | `boolean` | `false` |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `then` | `exec` | — |
