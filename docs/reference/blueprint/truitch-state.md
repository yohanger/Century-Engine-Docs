---
title: "Get Truitch State"
sidebar_position: 181
---

Reads whether the stream is live, playing and followed, and its viewers.

| Field | Value |
| --- | --- |
| Identifier | `truitch.state` |
| Category | Truitch |
| Kind | `pure` |

## Input pins

No pins in this direction.

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `live` | `boolean` | `false` |
| `playing` | `boolean` | `false` |
| `following` | `boolean` | `false` |
| `viewers` | `number` | `0` |
