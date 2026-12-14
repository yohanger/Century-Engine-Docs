---
title: "CollisionShape3D"
sidebar_position: 9
---

Defines the collision geometry of a body or Area3D without creating an independent body. A compatible physical parent is required; a triangular mesh is restricted to static bodies with a mesh source.

| Field | Value |
| --- | --- |
| Registry identifier | `collisionshape3d` |
| Base type | [Node3D](node3d.md) |
| Category | Physics |

## Variants

| Identifier | Purpose |
| --- | --- |
| `box` | Rectangular collision volume. |
| `sphere` | Spherical collision volume. |
| `capsule` | Rounded capsule, useful for characters. |
| `mesh` | Triangle mesh from a static source; static bodies only. |

## Selected declared fields

| Field | Initial value | Purpose |
| --- | --- | --- |
| `props.disabled` | `false` | Shape disabled |
| `props.affectNavigation` | `true` | Navigation participation |
| `props.shape` | `{"type":"BoxShape3D","size":[1,1,1]}` | Box variant creation; other variants use different Shape3D records |

These are the observed model or creation defaults, not an exhaustive Inspector or runtime property list. Inherited fields remain documented on the base type.

## Lifecycle

Registered nodes inherit the common lifecycle signal metadata. See [node lifecycle](../../fundamentals/execution-order.md) for activation, processing and exit order.

## Related nodes

[StaticBody3D](staticbody3d.md), [RigidBody3D](rigidbody3d.md), [CharacterBody3D](characterbody3d.md), [Area3D](area3d.md).

## Scripting: declared types

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
interface CollisionShape3DHandle extends NodeHandle {
  readonly type: 'collisionshape3d'
  size: Vec3
  radius: number
  height: number
  disabled: boolean
}
interface CollisionShape3DNodeScriptHandle extends NodeScriptHandle, CollisionShape3DHandle {
  readonly type: 'collisionshape3d'
}
```

[NodeHandle](../api/node.md).
