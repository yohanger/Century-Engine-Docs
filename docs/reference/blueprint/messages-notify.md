---
title: "Show Phone Notification"
sidebar_position: 149
---

Shows a phone notification. Several notifications wait for their turn.

| Field | Value |
| --- | --- |
| Identifier | `messages.notify` |
| Category | Messages |
| Kind | `effect` |

## Input pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `in` | `exec` | — |
| `title` | `string` | `""` |
| `text` | `string` | `""` |
| `titleKey` | `string` | `""` |
| `key` | `string` | `""` |
| `avatar` | `asset:texture` | `""` |
| `seconds` | `number` | `4` |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `then` | `exec` | — |
