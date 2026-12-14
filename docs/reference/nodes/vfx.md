---
title: "VFX 3D"
sidebar_position: 44
---

Emits configurable 3D visual effects. Assign the effect resource and parameters and control runtime activation; it is not a solid physical volume.

| Field | Value |
| --- | --- |
| Registry identifier | `vfx` |
| Base type | [Node3D](node3d.md) |
| Category | Rendering |

## Selected declared fields

| Field | Initial value | Purpose |
| --- | --- | --- |
| `props.vfxId` | `""` | Effect resource |
| `props.enabled` | `true` | Activation |
| `props.seed` | `1` | Seed |

These are the observed model or creation defaults, not an exhaustive Inspector or runtime property list. Inherited fields remain documented on the base type.

## Lifecycle

Registered nodes inherit the common lifecycle signal metadata. See [node lifecycle](../../fundamentals/execution-order.md) for activation, processing and exit order.

## Related nodes

[Event](event.md), [Light](light.md).

## Scripting: declared types

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
interface VfxHandle extends NodeHandle {
  readonly type: 'vfx'
  enabled: boolean
}
interface VfxNodeScriptHandle extends NodeScriptHandle, VfxHandle {
  readonly type: 'vfx'
}
```

[NodeHandle](../api/node.md).
