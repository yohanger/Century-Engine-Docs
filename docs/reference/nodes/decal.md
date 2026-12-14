---
title: "Decal"
sidebar_position: 30
---

Projects a texture onto scene surfaces for marks or details. Requires a texture and compatible receiving geometry; it is not an independent physical surface.

| Field | Value |
| --- | --- |
| Registry identifier | `decal` |
| Base type | [Node3D](node3d.md) |
| Category | Rendering |

## Selected declared fields

| Field | Initial value | Purpose |
| --- | --- | --- |
| `props.targetId` | `""` | Target mesh |
| `props.image` | `""` | Image asset |
| `props.size` | `[1,1,0.5]` | Projection dimensions |
| `props.opacity` | `1` | Opacity |

These are the observed model or creation defaults, not an exhaustive Inspector or runtime property list. Inherited fields remain documented on the base type.

## Lifecycle

Registered nodes inherit the common lifecycle signal metadata. See [node lifecycle](../../fundamentals/execution-order.md) for activation, processing and exit order.

## Related nodes

[Mesh3D](mesh.md).

## Scripting: declared types

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
interface DecalHandle extends NodeHandle {
  readonly type: 'decal'
  image: ResourceRef<'textures'>
  size: Vec3
  opacity: number
}
interface DecalNodeScriptHandle extends NodeScriptHandle, DecalHandle {
  readonly type: 'decal'
}
```

[NodeHandle](../api/node.md).
