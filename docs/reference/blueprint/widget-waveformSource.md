---
title: "Set Waveform Source"
sidebar_position: 82
---

Sets an AudioSource as the waveform source; both controls must belong to the same Widget instance.

| Field | Value |
| --- | --- |
| Identifier | `widget.waveformSource` |
| Category | Multimedia |
| Kind | `effect` |

## Input pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `in` | `exec` | — |
| `target` | `control:Waveform` | — |
| `source` | `control:AudioSource` | — |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `then` | `exec` | — |
