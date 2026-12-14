---
title: "Lightmass Importance Volume"
sidebar_position: 19
---

Prioritizes a region during Lightmass construction. It affects lighting bake, does not emit light and does not obstruct movement.

| Field | Value |
| --- | --- |
| Registry identifier | `lightmassImportanceVolume` |
| Base type | [Node3D](node3d.md) |
| Category | Rendering |

## Selected declared fields

| Field | Initial value | Purpose |
| --- | --- | --- |
| `props.weight` | `4` | Bake priority weight |

These are the observed model or creation defaults, not an exhaustive Inspector or runtime property list. Inherited fields remain documented on the base type.

## Lifecycle

Registered nodes inherit the common lifecycle signal metadata. See [node lifecycle](../../fundamentals/execution-order.md) for activation, processing and exit order.

## Related nodes

[Light](light.md), [Sky Light](skyLight.md).

## Scripting: declared types

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
interface LightmassImportanceVolumeHandle extends NodeHandle {
  readonly type: 'lightmassImportanceVolume'
}
interface LightmassImportanceVolumeNodeScriptHandle extends NodeScriptHandle, LightmassImportanceVolumeHandle {
  readonly type: 'lightmassImportanceVolume'
}
```

[NodeHandle](../api/node.md).
