---
title: "CharacterBody3D"
sidebar_position: 7
---

Represents controlled character motion, including velocity, slopes and steps. It needs compatible collision geometry and movement logic rather than free rigid-body simulation.

| Field | Value |
| --- | --- |
| Registry identifier | `characterbody3d` |
| Base type | [Node3D](node3d.md) |
| Category | Physics |

## Selected declared fields

| Field | Initial value | Purpose |
| --- | --- | --- |
| `props.velocity` | `[0,0,0]` | Velocity |
| `props.maxSlopeAngle` | `50` | Maximum slope in degrees |
| `props.stepHeight` | `0.35` | Step height (m) |
| `props.floorSnap` | `0.5` | Floor snap |
| `props.gravity` | `9.81` | Gravity |
| `props.mass` | `80` | Mass |

These are the observed model or creation defaults, not an exhaustive Inspector or runtime property list. Inherited fields remain documented on the base type.

## Lifecycle

Registered nodes inherit the common lifecycle signal metadata. See [node lifecycle](../../fundamentals/execution-order.md) for activation, processing and exit order.

## Related nodes

[CollisionShape3D](collisionshape3d.md), [Navigation](navigation.md).

## Scripting: declared types

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
interface CharacterBody3DHandle extends NodeHandle {
  readonly type: 'characterbody3d'
  gravity: number
  maxSlopeAngle: number
  mass: number
  stepHeight: number
  floorSnap: number
  velocity: Vec3
  configureMotion(patch: { gravity?: number | null; maxSlopeAngle?: number | null; stepHeight?: number | null; fallGravity?: number | null; terminalSpeed?: number | null }): void
  resizeShape(resource: { type: 'BoxShape3D'; size: Vec3 } | { type: 'SphereShape3D'; radius: number } | { type: 'CapsuleShape3D'; radius: number; height: number }): boolean
  resizeCapsule(radius: number, height: number): boolean
  readonly ground: 'stable' | 'steep' | 'air'
  readonly onFloor: boolean
  readonly swimming: boolean
  readonly waterDepth: number
  readonly onWall: boolean
  readonly onCeiling: boolean
}
interface CharacterBody3DNodeScriptHandle extends NodeScriptHandle, CharacterBody3DHandle {
  readonly type: 'characterbody3d'
}
```

[NodeHandle](../api/node.md).
