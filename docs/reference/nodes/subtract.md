---
title: "Substract"
sidebar_position: 12
---

Defines a cutting region for constructive geometry. It requires intersecting compatible geometry; the cutter is not solid level geometry.

| Field | Value |
| --- | --- |
| Registry identifier | `subtract` |
| Base type | [Node3D](node3d.md) |
| Category | Geometry |

## Selected declared fields

| Field | Initial value | Purpose |
| --- | --- | --- |
| `props.steps` | `8` | Step count |
| `props.turn` | `0` | Turn |
| `props.receiverId` | `""` | Receiver reference |
| `props.composeWithMeshSubtract` | `false` | Composition |

These are the observed model or creation defaults, not an exhaustive Inspector or runtime property list. Inherited fields remain documented on the base type.

## Lifecycle

Registered nodes inherit the common lifecycle signal metadata. See [node lifecycle](../../fundamentals/execution-order.md) for activation, processing and exit order.

## Related nodes

[Mesh3D](mesh.md), [Mesh Substract](meshSubtract.md).

## Scripting: declared types

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
interface SubtractHandle extends NodeHandle {
  readonly type: 'subtract'
}
interface SubtractNodeScriptHandle extends NodeScriptHandle, SubtractHandle {
  readonly type: 'subtract'
}
```

[NodeHandle](../api/node.md).
