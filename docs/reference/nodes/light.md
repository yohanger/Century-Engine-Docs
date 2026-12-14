---
title: "Light"
sidebar_position: 14
---

Illuminates the scene using direct light with configurable energy, shadows and effects. Range and mobility depend on the variant and renderer. Bake static lighting when the selected workflow requires it.

| Field | Value |
| --- | --- |
| Registry identifier | `light` |
| Base type | [Node3D](node3d.md) |
| Category | Rendering |

## Variants

| Identifier | Purpose |
| --- | --- |
| `omni` | Radial point emitter with range. |
| `spot` | Directed cone with angle and range. |
| `directional` | Parallel rays; no finite influence radius. |
| `area` | Rectangular emitter with width and height. |
| `candle` | Warm point light with candle effect. |
| `torch` | Point light with fire effect. |
| `phosphor` | Point light with phosphorescent effect. |
| `neon` | Point light with neon effect. |
| `strobe` | Spotlight with alarm or strobe effect. |
| `lamp` | Warm point-light preset. |
| `moon` | Directional moonlight preset. |

## Selected declared fields

| Field | Initial value | Purpose |
| --- | --- | --- |
| `light.type` | `"omni"` | Default variant |
| `light.energy` | `1.5` | Energy for default omni |
| `light.range` | `12` | Range |
| `light.decay` | `2` | Decay |
| `light.spotAngle` | `45` | Spot angle |
| `light.areaWidth` | `2` | Area width |
| `light.areaHeight` | `1` | Area height |
| `light.shadow` | `false` | Shadow for default omni |
| `light.style` | `"steady"` | Style |
| `light.speed` | `1` | Speed |
| `light.amount` | `0.5` | Amount |
| `light.phase` | `0` | Phase |
| `light.flareOn` | `false` | Flare enabled |
| `light.flareSize` | `72` | Flare size |
| `light.flareIntensity` | `1` | Flare intensity |

These are the observed model or creation defaults, not an exhaustive Inspector or runtime property list. Inherited fields remain documented on the base type.

## Lifecycle

Registered nodes inherit the common lifecycle signal metadata. See [node lifecycle](../../fundamentals/execution-order.md) for activation, processing and exit order.

## Related nodes

[Sky Light](skyLight.md), [Lightmass Importance Volume](lightmassImportanceVolume.md).

## Scripting: declared types

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
interface LightNodeHandle extends NodeHandle {
  readonly type: 'light'
  temperature: number
  flareOn: boolean
  flareSize: number
  shadowDistance: number
  style: "steady" | "candle" | "torch" | "pulse" | "neon" | "strobe"
  range: number
  spotAngle: number
  penumbra: number
  areaWidth: number
  areaHeight: number
  speed: number
  amount: number
  flareIntensity: number
  shadowBias: number
  shadowNormalBias: number
  readonly light: LightHandle
}
interface LightNodeScriptHandle extends NodeScriptHandle, LightNodeHandle {
  readonly type: 'light'
  readonly light: LightHandle
}
```

[NodeHandle](../api/node.md), [MeshControls / LightHandle](../api/materials-and-light.md).
