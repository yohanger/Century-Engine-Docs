---
title: "Area3D"
sidebar_position: 8
---

Detects physical overlap with bodies and other areas through native signals. Configure monitoring and collision masks; attach a shape. Unlike Trigger, its authority is physics overlap.

| Field | Value |
| --- | --- |
| Registry identifier | `area3d` |
| Base type | [Node3D](node3d.md) |
| Category | Physics |

## Selected declared fields

| Field | Initial value | Purpose |
| --- | --- | --- |
| `props.monitoring` | `true` | Detect other bodies/areas |
| `props.monitorable` | `true` | Can be monitored by other areas |

These are the observed model or creation defaults, not an exhaustive Inspector or runtime property list. Inherited fields remain documented on the base type.

## Lifecycle

Registered nodes inherit the common lifecycle signal metadata. See [node lifecycle](../../fundamentals/execution-order.md) for activation, processing and exit order.

Its own native signals are `body_entered`, `body_exited`, `area_entered` and `area_exited`. They are emitted by Jolt/NodeSpatialRuntime during physics, when monitoring is active and the corresponding body or monitorable area is detected. The declared `event` argument has fields `areaId`, `type` and `id`.

## Related nodes

[CollisionShape3D](collisionshape3d.md), [Trigger](trigger.md).

## Scripting: declared types

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
interface Area3DHandle extends NodeHandle {
  readonly type: 'area3d'
  monitoring: boolean
  monitorable: boolean
  overlaps(): { type: 'body' | 'area'; id: string }[]
}
interface Area3DNodeScriptHandle extends NodeScriptHandle, Area3DHandle {
  readonly type: 'area3d'
}
```

[NodeHandle](../api/node.md).
