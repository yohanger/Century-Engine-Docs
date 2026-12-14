---
title: "3D model"
sidebar_position: 28
---

Instantiates an imported 3D model resource. Assign a valid imported model. Use Mesh Filter for unified Mesh3D authoring where applicable.

| Field | Value |
| --- | --- |
| Registry identifier | `model` |
| Base type | [Node3D](node3d.md) |
| Category | Geometry |

## Selected declared fields

| Field | Initial value | Purpose |
| --- | --- | --- |
| `props.collider` | `"box"` | Legacy collider setting |

These are the observed model or creation defaults, not an exhaustive Inspector or runtime property list. Inherited fields remain documented on the base type.

## Lifecycle

Registered nodes inherit the common lifecycle signal metadata. See [node lifecycle](../../fundamentals/execution-order.md) for activation, processing and exit order.

## Related nodes

[Mesh3D](mesh.md), [AnimationTree](animationtree.md).

## Scripting: declared types

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
interface ModelHandle extends NodeHandle {
  readonly type: 'model'
  readonly materialSlots: string[]
  getMaterial(slot: string): string
  setMaterial(slot: string, material: ResourceRef<'materials'>): void
  castShadow: boolean
}
interface ModelNodeScriptHandle extends NodeScriptHandle, ModelHandle {
  readonly type: 'model'
}
```

[NodeHandle](../api/node.md).
