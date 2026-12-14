---
title: "Audio source"
sidebar_position: 38
---

Plays audio clips through spatial or non-spatial UI sources. Assign a valid clip and playback settings; distance attenuation applies to the spatial variant.

| Field | Value |
| --- | --- |
| Registry identifier | `audio` |
| Base type | [Node3D](node3d.md) |
| Category | Audio |

## Variants

| Identifier | Purpose |
| --- | --- |
| `audio3d` | Spatial sound with attenuation. |
| `audioui` | Non-spatial UI sound. |

## Selected declared fields

| Field | Initial value | Purpose |
| --- | --- | --- |
| `props.clip` | `""` | Audio asset |
| `props.group` | `"ambient"` | 3D creation group; UI uses ui |
| `props.mode` | `"3d"` | 3D creation mode; UI uses ui |
| `props.volume` | `1` | Gain |
| `props.pitch` | `1` | Playback pitch |
| `props.loop` | `false` | Loop |
| `props.playOnStart` | `true` | Autoplay |
| `props.mute` | `false` | Mute |
| `props.delay` | `0` | Delay |
| `props.minDistance` | `1` | Near distance |
| `props.maxDistance` | `30` | Far distance |
| `props.rolloff` | `"logarithmic"` | Attenuation |
| `props.spread` | `360` | Authored spread |
| `props.coneInner` | `360` | Inner cone |
| `props.coneOuter` | `360` | Outer cone |
| `props.coneOuterGain` | `0` | Outside cone gain |
| `props.hrtf` | `false` | HRTF |
| `props.occlusion` | `false` | Occlusion |

These are the observed model or creation defaults, not an exhaustive Inspector or runtime property list. Inherited fields remain documented on the base type.

## Lifecycle

Registered nodes inherit the common lifecycle signal metadata. See [node lifecycle](../../fundamentals/execution-order.md) for activation, processing and exit order.

The additional native signal `finished` is tied to natural audio completion.

## Related nodes

[Event](event.md).

## Scripting: declared types

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
interface AudioNodeHandle extends NodeHandle {
  readonly type: 'audio'
  readonly playing: boolean
  volume: number
  pitch: number
  play(): Promise<void>
  stop(fade?: number): void
  pause(): void
  resume(): void
}
interface AudioNodeScriptHandle extends NodeScriptHandle, AudioNodeHandle {
  readonly type: 'audio'
}
```

[NodeHandle](../api/node.md).
