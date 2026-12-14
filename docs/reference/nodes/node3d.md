---
title: "Node3D"
sidebar_position: 3
---

Groups objects under a shared local transform. A container does not create a mesh or a physics body by itself.

| Field | Value |
| --- | --- |
| Registry identifier | `node3d` |
| Base type | [Node](node.md) |
| Category | Structure |

## Selected declared fields

| Field | Initial value | Purpose |
| --- | --- | --- |
| `position` | `[0,0,0]` | Local spatial coordinates |
| `rotation` | `[0,0,0]` | Degrees |
| `scale` | `[1,1,1]` | Scale factors |

These are the observed model or creation defaults, not an exhaustive Inspector or runtime property list. Inherited fields remain documented on the base type.

## Lifecycle

Registered nodes inherit the common lifecycle signal metadata. See [node lifecycle](../../fundamentals/execution-order.md) for activation, processing and exit order.

## Related nodes

[Node](node.md), [Mesh3D](mesh.md).

## Scripting: declared types

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
interface Node3DHandle extends NodeHandle {
  readonly type: 'node3d'
  pourRate: number
  liquidShape: "cylinder" | "box"
  liquidSize: Vec3
}
interface Node3DNodeScriptHandle extends NodeScriptHandle, Node3DHandle {
  readonly type: 'node3d'
}
```

[NodeHandle](../api/node.md).
