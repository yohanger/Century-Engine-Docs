---
title: "Mesh Substract"
sidebar_position: 13
---

Uses a mesh as a geometry cutter. Assign a valid source mesh and edit the source to change the cut.

| Field | Value |
| --- | --- |
| Registry identifier | `meshSubtract` |
| Base type | [Node3D](node3d.md) |
| Category | Geometry |

## Selected declared fields

| Field | Initial value | Purpose |
| --- | --- | --- |
| `props.sourceId` | `""` | Source mesh |
| `props.autoInset` | `0.1` | Automatic inset |

These are the observed model or creation defaults, not an exhaustive Inspector or runtime property list. Inherited fields remain documented on the base type.

## Lifecycle

Registered nodes inherit the common lifecycle signal metadata. See [node lifecycle](../../fundamentals/execution-order.md) for activation, processing and exit order.

## Related nodes

[Mesh3D](mesh.md), [Substract](subtract.md).

## Scripting: declared types

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
interface MeshSubtractHandle extends NodeHandle {
  readonly type: 'meshSubtract'
}
interface MeshSubtractNodeScriptHandle extends NodeScriptHandle, MeshSubtractHandle {
  readonly type: 'meshSubtract'
}
```

[NodeHandle](../api/node.md).
