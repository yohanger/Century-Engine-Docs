---
title: "Sky Light"
sidebar_position: 16
---

Provides ambient illumination from a cubemap or SkyMap. Select its source and intensity; it does not replace direct lights or define the sky by itself.

| Field | Value |
| --- | --- |
| Registry identifier | `skyLight` |
| Base type | [Node3D](node3d.md) |
| Category | Rendering |

## Selected declared fields

| Field | Initial value | Purpose |
| --- | --- | --- |
| `props.source` | `"SpecifiedCubemap"` | Ambient source |
| `props.skyMapId` | `""` | SkyMap reference |
| `props.assetId` | `""` | Asset reference |
| `props.intensity` | `1` | Intensity |
| `props.lowerHemisphereBlack` | `true` | Lower hemisphere |
| `props.captureDistance` | `10` | Capture distance |

These are the observed model or creation defaults, not an exhaustive Inspector or runtime property list. Inherited fields remain documented on the base type.

## Lifecycle

Registered nodes inherit the common lifecycle signal metadata. See [node lifecycle](../../fundamentals/execution-order.md) for activation, processing and exit order.

## Related nodes

[SkyMap](skyMap.md), [Light](light.md).

## Scripting: declared types

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
interface SkyLightHandle extends NodeHandle {
  readonly type: 'skyLight'
  intensity: number
}
interface SkyLightNodeScriptHandle extends NodeScriptHandle, SkyLightHandle {
  readonly type: 'skyLight'
}
```

[NodeHandle](../api/node.md).
