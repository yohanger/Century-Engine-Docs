---
title: "SkyMap"
sidebar_position: 15
---

Defines the sky and its environmental phases, including optional celestial synchronization. Sky Light is the separate ambient lighting source.

| Field | Value |
| --- | --- |
| Registry identifier | `skyMap` |
| Base type | [Node3D](node3d.md) |
| Category | Rendering |

## Selected declared fields

| Field | Initial value | Purpose |
| --- | --- | --- |
| `props.skyPhases` | `[]` | Sky phases |
| `props.syncCelestial` | `false` | Celestial sync |

These are the observed model or creation defaults, not an exhaustive Inspector or runtime property list. Inherited fields remain documented on the base type.

## Lifecycle

Registered nodes inherit the common lifecycle signal metadata. See [node lifecycle](../../fundamentals/execution-order.md) for activation, processing and exit order.

## Related nodes

[Sky Light](skyLight.md), [Light](light.md).

## Scripting: declared types

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
interface SkyMapHandle extends NodeHandle {
  readonly type: 'skyMap'
  material: ResourceRef<'environmentMaterials'>
  setMaterial(material: ResourceRef<'environmentMaterials'>): void
  readonly projection: string
}
interface SkyMapNodeScriptHandle extends NodeScriptHandle, SkyMapHandle {
  readonly type: 'skyMap'
}
```

[NodeHandle](../api/node.md).
