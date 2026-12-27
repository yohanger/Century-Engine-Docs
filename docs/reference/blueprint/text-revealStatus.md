---
title: "Read Text Cursor"
sidebar_position: 113
---

Reads whether the reveal is complete, waiting for the player, and its elapsed time.

| Field | Value |
| --- | --- |
| Identifier | `text.revealStatus` |
| Category | Text |
| Kind | `pure` |

## Input pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `message` | `object` | `{}` |
| `cursor` | `object` | `{}` |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `complete` | `boolean` | `false` |
| `waiting` | `boolean` | `false` |
| `elapsed` | `number` | `0` |
