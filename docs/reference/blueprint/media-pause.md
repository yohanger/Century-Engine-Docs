---
title: "Pause Media"
sidebar_position: 86
---

Requests pausing the selected media source and returns state.

| Field | Value |
| --- | --- |
| Identifier | `media.pause` |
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
