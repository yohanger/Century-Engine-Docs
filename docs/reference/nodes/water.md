---
title: "Water"
sidebar_position: 34
---

Represents water surfaces: dripping plane, ocean, lake, pond, river or puddle. Set the shape and water parameters; a surface is not a bounded FluidContainer3D vessel.

| Field | Value |
| --- | --- |
| Registry identifier | `water` |
| Base type | [Node3D](node3d.md) |
| Category | Environment |

## Variants

| Identifier | Purpose |
| --- | --- |
| `ocean` | Large ocean surface. |
| `rect` | Rectangular lake or pool. |
| `circle` | Circular pond with radius. |
| `river` | River defined by a path and width. |
| `drip` | Still plane with falling drops; no swimming. This is the default when adding Water. |
| `puddle` | Visual sheet with an irregular outline: it reflects and ripples, but nothing floats or swims in it. |

## Selected declared fields

| Field | Initial value | Purpose |
| --- | --- | --- |
| `props.shape` | `"ocean"` | Shape |
| `props.size` | `4000` | Ocean side |
| `props.width` | `40` | Rectangle width |
| `props.length` | `40` | Rectangle length |
| `props.radius` | `20` | Circle radius |
| `props.riverWidth` | `8` | River width |
| `props.points` | `[[-20,0,0],[0,0,0],[20,0,0]]` | River control points |
| `props.closed` | `false` | Closed path |
| `props.smooth` | `true` | Smooth path |
| `props.res` | `1.5` | Cell size |
| `props.flowSpeed` | `0` | Flow speed m/s |
| `props.flowDir` | `0` | Flow direction in degrees |

These are the observed model or creation defaults, not an exhaustive Inspector or runtime property list. Inherited fields remain documented on the base type.

## Lifecycle

Registered nodes inherit the common lifecycle signal metadata. See [node lifecycle](../../fundamentals/execution-order.md) for activation, processing and exit order.

## Related nodes

[Fluid container](fluidcontainer3d.md).

## Scripting: declared types

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
interface WaterHandle extends NodeHandle {
  readonly type: 'water'
  color: string
  deepColor: string
  opacity: number
  roughness: number
  foam: number
  clarity: number
  shoreFoam: number
  shoreWidth: number
  faceted: boolean
  waveHeight: number
  waveLength: number
  waveSpeed: number
  wind: number
  windDir: number
  ripples: number
  rippleScale: number
  texture: ResourceRef<'textures'>
  textureMode: 'color' | 'normal'
  textureScale: number
  textureSpeed: number
  textureStrength: number
  reflection: number
  layerTexture: ResourceRef<'textures'> | 'builtin:leaves' | 'builtin:algae'
  layerScale: number
  layerAmount: number
  layerDepth: number
  layerSpeed: number
  drips: number
  dripColor: string
}
interface WaterNodeScriptHandle extends NodeScriptHandle, WaterHandle {
  readonly type: 'water'
}
```

[NodeHandle](../api/node.md).
