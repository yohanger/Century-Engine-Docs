---
title: "Cloud"
sidebar_position: 45
---

Draws one volumetric cloud sky moved by the shared scene wind, with lightning only during storms. It is drawn over SkyMap and does not replace it; the position of the node has no effect.

| Field | Value |
| --- | --- |
| Registry identifier | `cloud` |
| Base type | [Node3D](node3d.md) |
| Category | Environment |

## Selected declared fields

| Field | Initial value | Purpose |
| --- | --- | --- |
| `props.mode` | `"world"` | Follow the scene weather, or force one phenomenon |
| `props.coverage` | `0` | Coverage offset, -1 to 1 |
| `props.density` | `1` | Density, 0.1 to 3 |
| `props.scale` | `1` | Cloud size, 0.25 to 4 |
| `props.altitude` | `900` | Height in metres, 200 to 4000 |
| `props.speed` | `1` | Movement speed, 0 to 10 |
| `props.highClouds` | `0.5` | High thin clouds, 0 to 1 |
| `props.color` | `"#ffffff"` | Lit colour |
| `props.shadowColor` | `"#6d7889"` | Shadow colour |
| `props.lightning` | `true` | Lightning during storms |
| `props.quality` | `"medium"` | low, medium or high |

These are the observed model or creation defaults, not an exhaustive Inspector or runtime property list. Inherited fields remain documented on the base type.

## Lifecycle

Registered nodes inherit the common lifecycle signal metadata. See [node lifecycle](../../fundamentals/execution-order.md) for activation, processing and exit order.

## Related nodes

[SkyMap](skyMap.md), [Sky Light](skyLight.md).

## Scripting: declared types

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
interface CloudHandle extends NodeHandle {
  readonly type: 'cloud'
  coverage: number
  density: number
  scale: number
  altitude: number
  speed: number
  highClouds: number
  color: string
  shadowColor: string
}
interface CloudNodeScriptHandle extends NodeScriptHandle, CloudHandle {
  readonly type: 'cloud'
}
```

[NodeHandle](../api/node.md).
