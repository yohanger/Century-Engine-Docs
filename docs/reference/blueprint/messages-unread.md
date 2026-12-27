---
title: "Get Unread Messages"
sidebar_position: 153
---

Counts the unread messages of a chat, or of all chats.

| Field | Value |
| --- | --- |
| Identifier | `messages.unread` |
| Category | Messages |
| Kind | `pure` |

## Input pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `chat` | `string` | `""` |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `count` | `number` | `0` |
