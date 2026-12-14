---
title: "Seek Media"
sidebar_position: 88
---

Requests seeking media to the specified seconds, returning state.

| Field | Value |
| --- | --- |
| Identifier | `media.seek` |
| Category | Multimedia |
| Kind | `latent` |

## Input pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `in` | `exec` | — |
| `target` | `control:AudioSource\|VideoSurface` | — |
| `seconds` | `number` | `0` |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `then` | `exec` | — |
| `state` | `object` | `{}` |
