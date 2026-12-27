---
title: "Add PC File"
sidebar_position: 167
---

Creates or replaces a text, image or video file. Without content it creates a folder.

| Field | Value |
| --- | --- |
| Identifier | `pc.addFile` |
| Category | PC |
| Kind | `effect` |

## Input pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `in` | `exec` | — |
| `path` | `string` | `""` |
| `text` | `string` | `""` |
| `key` | `string` | `""` |
| `image` | `asset:texture` | `""` |
| `video` | `asset:video` | `""` |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `then` | `exec` | — |
