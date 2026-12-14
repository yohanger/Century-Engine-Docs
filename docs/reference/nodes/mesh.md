---
title: "Mesh3D"
sidebar_position: 31
---

Represents editable 3D geometry using Mesh Filter, shared resources and materials. Choose a primitive or imported mesh; physics depends on collision configuration and body ownership.

| Field | Value |
| --- | --- |
| Registry identifier | `mesh` |
| Base type | [Node3D](node3d.md) |
| Category | Geometry |

## Selected declared fields

| Field | Initial value | Purpose |
| --- | --- | --- |
| `props.meshFilter` | `"cube"` | Default filter if variant is unknown |
| `props.collider` | `"trimesh"` | Legacy collider setting |
| `color` | `"#9aa4b5"` | Creation color |

These are the observed model or creation defaults, not an exhaustive Inspector or runtime property list. Inherited fields remain documented on the base type.

## Lifecycle

Registered nodes inherit the common lifecycle signal metadata. See [node lifecycle](../../fundamentals/execution-order.md) for activation, processing and exit order.

## Related nodes

[3D model](model.md), [AnimationTree](animationtree.md), [CollisionShape3D](collisionshape3d.md).

## Scripting: declared types

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
interface MeshHandle extends NodeHandle, MeshControls {
  readonly type: 'mesh'
}
interface MeshNodeScriptHandle extends NodeScriptHandle, MeshHandle {
  readonly type: 'mesh'
}
```

[NodeHandle](../api/node.md), [MeshControls / LightHandle](../api/materials-and-light.md).
