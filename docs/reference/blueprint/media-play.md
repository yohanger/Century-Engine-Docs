---
title: "Play Media"
sidebar_position: 85
---

Requests media playback and returns state; the operation may wait for a promise.

| Field | Value |
| --- | --- |
| Identifier | `media.play` |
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
