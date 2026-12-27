---
title: "Install Phone App"
sidebar_position: 154
---

Installs or updates a phone app.

| Field | Value |
| --- | --- |
| Identifier | `phone.app` |
| Category | Phone |
| Kind | `effect` |

## Input pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `in` | `exec` | — |
| `app` | `string` | `""` |
| `name` | `string` | `""` |
| `nameKey` | `string` | `""` |
| `widget` | `string` | `""` |
| `icon` | `asset:texture` | `""` |
| `color` | `string` | `""` |
| `dock` | `boolean` | `false` |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `then` | `exec` | — |
