---
title: "Set Chat Typing"
sidebar_position: 152
---

Shows or hides the typing indicator of a chat.

| Field | Value |
| --- | --- |
| Identifier | `messages.typing` |
| Category | Messages |
| Kind | `effect` |

## Input pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `in` | `exec` | — |
| `chat` | `string` | `""` |
| `typing` | `boolean` | `true` |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `then` | `exec` | — |
