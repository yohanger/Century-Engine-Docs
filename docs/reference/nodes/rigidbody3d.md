---
title: "RigidBody3D"
sidebar_position: 6
---

Represents dynamic objects affected by mass, gravity and forces. Use compatible collision shapes; physics owns movement during play.

| Field | Value |
| --- | --- |
| Registry identifier | `rigidbody3d` |
| Base type | [Node3D](node3d.md) |
| Category | Physics |

## Selected declared fields

| Field | Initial value | Purpose |
| --- | --- | --- |
| `props.mass` | `1` | Mass |
| `props.gravityScale` | `1` | Gravity multiplier |
| `props.linearDamping` | `0.05` | Linear damping |
| `props.angularDamping` | `0.05` | Angular damping |
| `props.friction` | `0.5` | Contact friction |
| `props.restitution` | `0` | Restitution |
| `props.canSleep` | `true` | Sleeping allowed |

These are the observed model or creation defaults, not an exhaustive Inspector or runtime property list. Inherited fields remain documented on the base type.

## Lifecycle

Registered nodes inherit the common lifecycle signal metadata. See [node lifecycle](../../fundamentals/execution-order.md) for activation, processing and exit order.

## Related nodes

[CollisionShape3D](collisionshape3d.md), [StaticBody3D](staticbody3d.md).

## Scripting: declared types

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
interface RigidBody3DHandle extends NodeHandle {
  readonly type: 'rigidbody3d'
  friction: number
  restitution: number
  gravityScale: number
  linearDamping: number
  angularDamping: number
  canSleep: boolean
  readonly mass: number
  velocity: Vec3
  push(impulse: Vec3, at?: Vec3): void
  applyForce(force: Vec3, at?: Vec3): void
}
interface RigidBody3DNodeScriptHandle extends NodeScriptHandle, RigidBody3DHandle {
  readonly type: 'rigidbody3d'
}
```

[NodeHandle](../api/node.md).
