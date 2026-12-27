---
title: "Start Truitch Stream"
sidebar_position: 171
---

Starts a stream and plays its video.

| Field | Value |
| --- | --- |
| Identifier | `truitch.live` |
| Category | Truitch |
| Kind | `effect` |

## Input pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `in` | `exec` | — |
| `channel` | `string` | `""` |
| `title` | `string` | `""` |
| `titleKey` | `string` | `""` |
| `category` | `string` | `""` |
| `video` | `asset:video` | `""` |
| `image` | `asset:texture` | `""` |
| `avatar` | `asset:texture` | `""` |
| `viewers` | `number` | `0` |
| `followers` | `number` | `0` |
| `loop` | `boolean` | `false` |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `then` | `exec` | — |
