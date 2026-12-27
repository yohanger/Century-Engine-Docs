---
title: "Install PC Program"
sidebar_position: 160
---

Installs or updates a PC program with its window size.

| Field | Value |
| --- | --- |
| Identifier | `pc.app` |
| Category | PC |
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
| `width` | `number` | `640` |
| `height` | `number` | `480` |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `then` | `exec` | — |
