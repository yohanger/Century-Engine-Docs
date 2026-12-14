---
title: "StaticBody3D"
sidebar_position: 5
---

Gives stationary geometry a physics body. Add a compatible CollisionShape3D. Forces do not move a static body as they do a rigid body.

| Field | Value |
| --- | --- |
| Registry identifier | `staticbody3d` |
| Base type | [Node3D](node3d.md) |
| Category | Physics |

## Selected declared fields

| Field | Initial value | Purpose |
| --- | --- | --- |
| `props.friction` | `0.5` | Contact friction |
| `props.restitution` | `0` | Restitution |
| `props.affectNavigation` | `true` | Navigation participation |

These are the observed model or creation defaults, not an exhaustive Inspector or runtime property list. Inherited fields remain documented on the base type.

## Lifecycle

Registered nodes inherit the common lifecycle signal metadata. See [node lifecycle](../../fundamentals/execution-order.md) for activation, processing and exit order.

## Related nodes

[CollisionShape3D](collisionshape3d.md), [RigidBody3D](rigidbody3d.md).

## Scripting: declared types

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
interface StaticBody3DHandle extends NodeHandle {
  readonly type: 'staticbody3d'
  friction: number
  restitution: number
}
interface StaticBody3DNodeScriptHandle extends NodeScriptHandle, StaticBody3DHandle {
  readonly type: 'staticbody3d'
}
```

[NodeHandle](../api/node.md).
