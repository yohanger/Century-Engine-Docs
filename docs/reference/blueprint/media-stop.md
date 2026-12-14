---
title: "Stop Media"
sidebar_position: 87
---

Requests stopping the selected media source and returns state.

| Field | Value |
| --- | --- |
| Identifier | `media.stop` |
| Category | Multimedia |
| Kind | `effect` |

## Input pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `in` | `exec` | — |
| `target` | `control:AudioSource\|VideoSurface` | — |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `then` | `exec` | — |
| `state` | `object` | `{}` |
