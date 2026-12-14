---
title: "PostProcessVolume"
sidebar_position: 24
---

Applies post-processing profiles with spatial influence and blending. Assign a profile and configure influence; effects depend on renderer support and the active view.

| Field | Value |
| --- | --- |
| Registry identifier | `postvolume` |
| Base type | [Node3D](node3d.md) |
| Category | Rendering |

## Selected declared fields

| Field | Initial value | Purpose |
| --- | --- | --- |
| `props.shape` | `"box"` | Volume shape |
| `props.profile` | `""` | Profile reference |
| `props.enabled` | `true` | Activation |
| `props.unbound` | `false` | Unbounded influence |
| `props.priority` | `0` | Priority |
| `props.weight` | `1` | Weight |
| `props.blendMode` | `"spatial"` | Blend mode |
| `props.blendDistance` | `2` | Blend distance |
| `props.blendTime` | `0` | Blend time |

These are the observed model or creation defaults, not an exhaustive Inspector or runtime property list. Inherited fields remain documented on the base type.

## Lifecycle

Registered nodes inherit the common lifecycle signal metadata. See [node lifecycle](../../fundamentals/execution-order.md) for activation, processing and exit order.

## Related nodes

[Camera](camera.md).

## Scripting: declared types

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
interface PostvolumeHandle extends NodeHandle {
  readonly type: 'postvolume'
  enabled: boolean
  unbound: boolean
  shape: 'box' | 'sphere'
  profile: ResourceRef<'profiles'>
  priority: number
  weight: number
  blendMode: 'instant' | 'spatial'
  blendDistance: number
  blendTime: number
  behavior: 'steady' | 'pulse' | 'breathing' | 'flicker' | 'intermittent' | 'disturbance' | 'custom'
  behaviorMin: number
  behaviorMax: number
  behaviorSpeed: number
  behaviorVariation: number
  behaviorSmoothness: number
  behaviorPhase: number
  behaviorSeed: number
}
interface PostvolumeNodeScriptHandle extends NodeScriptHandle, PostvolumeHandle {
  readonly type: 'postvolume'
}
```

[NodeHandle](../api/node.md).
