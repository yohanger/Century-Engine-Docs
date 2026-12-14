---
title: "AudioSource"
sidebar_position: 21
---

Provides a widget-owned audio source. Volume is clamped to 0–1; loop and muted are Boolean. It is not a scene Audio node.

Direct child capacity: 0.

## Type-specific initial properties

| Property | Declared initial value |
| --- | --- |
| `assetId` | `""` |
| `volume` | `1` |
| `loop` | `false` |
| `muted` | `false` |
| `audioGroup` | `"ui"` |
| `stateVariable` | `""` |

## Blueprint events

| Event | Data outputs |
| --- | --- |
| `mediaChanged` | `state:object` |
| `mediaLoaded` | `state:object` |
| `mediaPlayed` | `state:object` |
| `mediaPaused` | `state:object` |
| `mediaStopped` | `state:object` |
| `mediaEnded` | `state:object` |
| `mediaError` | `state:object` |

The table lists registered descriptors; delivery of a particular event requires an eligible control and runtime input or media state.

## Related property operations

[enabled](../blueprint/property-enabled--boolean.md), [assetId](../blueprint/property-assetId--asset--audio.md), [volume](../blueprint/property-volume--number.md), [loop](../blueprint/property-loop--boolean.md), [muted](../blueprint/property-muted--boolean.md), [audioGroup](../blueprint/property-audioGroup--string.md).
