---
title: "Prepare Media"
sidebar_position: 89
---

Requests preparing a media source; returns the resulting state.

| Field | Value |
| --- | --- |
| Identifier | `media.prepare` |
| Category | Multimedia |
| Kind | `latent` |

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
