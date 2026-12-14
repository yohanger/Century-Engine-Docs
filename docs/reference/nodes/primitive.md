---
title: "Primitive"
sidebar_position: 11
---

Legacy procedural geometry retained in existing scenes. For new objects use Mesh3D with a Mesh Filter instead of creating a Primitive node.

| Field | Value |
| --- | --- |
| Registry identifier | `primitive` |
| Base type | [Node3D](node3d.md) |
| Category | Geometry |

**Compatibility:** this type has `creatable: false`. Do not use it as a normal Add Node entry for new scenes.

## Variants

| Identifier | Purpose |
| --- | --- |
| `box` | Rectangular solid. |
| `ramp` | Inclined wedge. |
| `stairs` | Configurable stairway. |
| `cylinder` | Circular cylinder. |
| `cone` | Conical solid. |
| `sphere` | Spherical geometry. |
| `plane` | Flat surface. |

## Selected declared fields

| Field | Initial value | Purpose |
| --- | --- | --- |
| `mat.shader` | `"builtin:blockout"` | Legacy default shader |
| `mat.mapping` | `"object"` | Mapping |
| `mat.params` | `{}` | Parameters |

These are the observed model or creation defaults, not an exhaustive Inspector or runtime property list. Inherited fields remain documented on the base type.

## Lifecycle

Registered nodes inherit the common lifecycle signal metadata. See [node lifecycle](../../fundamentals/execution-order.md) for activation, processing and exit order.

## Related nodes

[Mesh3D](mesh.md).

## Scripting: declared types

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
interface PrimitiveHandle extends NodeHandle {
  readonly type: 'primitive'
  material: ResourceRef<'materials'>
  setMaterial(material: ResourceRef<'materials'>): void
  color: string
  roughness: number
  metallic: number
  opacity: number
}
interface PrimitiveNodeScriptHandle extends NodeScriptHandle, PrimitiveHandle {
  readonly type: 'primitive'
}
```

[NodeHandle](../api/node.md).
