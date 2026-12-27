---
title: "Send Chat Message"
sidebar_position: 148
---

Sends a message to a chat, creating the chat when needed, and notifies the player if it is not being read.

| Field | Value |
| --- | --- |
| Identifier | `messages.send` |
| Category | Messages |
| Kind | `effect` |

## Input pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `in` | `exec` | — |
| `chat` | `string` | `""` |
| `text` | `string` | `""` |
| `key` | `string` | `""` |
| `name` | `string` | `""` |
| `avatar` | `asset:texture` | `""` |
| `fromPlayer` | `boolean` | `false` |
| `notify` | `boolean` | `true` |
| `image` | `asset:texture` | `""` |
| `video` | `asset:video` | `""` |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `then` | `exec` | — |
