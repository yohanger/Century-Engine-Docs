---
title: "Open Chat"
sidebar_position: 150
---

Opens the phone on a chat, or on the inbox without a chat ID.

| Field | Value |
| --- | --- |
| Identifier | `messages.open` |
| Category | Messages |
| Kind | `effect` |

## Input pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `in` | `exec` | — |
| `chat` | `string` | `""` |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `then` | `exec` | — |
