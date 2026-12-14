---
title: "Light"
sidebar_position: 14
---

Ilumina la escena mediante luz directa con energía, sombras y efectos configurables. El alcance y movilidad dependen de la variante y renderer. Hornea iluminación estática cuando el flujo seleccionado lo requiera.

| Campo | Valor |
| --- | --- |
| Identificador de registro | `light` |
| Tipo base | [Node3D](node3d.md) |
| Categoría | Renderizado |

## Variantes

| Identificador | Propósito |
| --- | --- |
| `omni` | Emisor puntual radial con alcance. |
| `spot` | Cono dirigido con ángulo y alcance. |
| `directional` | Rayos paralelos; sin radio finito. |
| `area` | Emisor rectangular con ancho y alto. |
| `candle` | Luz puntual cálida con efecto de vela. |
| `torch` | Luz puntual con efecto de fuego. |
| `phosphor` | Luz puntual con efecto fosforescente. |
| `neon` | Luz puntual con efecto de neón. |
| `strobe` | Foco con efecto de alarma o estrobo. |
| `lamp` | Preset de luz puntual cálida. |
| `moon` | Preset de luz lunar direccional. |

## Campos declarados seleccionados

| Campo | Valor inicial | Propósito |
| --- | --- | --- |
| `light.type` | `"omni"` | Variante inicial |
| `light.energy` | `1.5` | Energía de omni inicial |
| `light.range` | `12` | Alcance |
| `light.decay` | `2` | Atenuación |
| `light.spotAngle` | `45` | Ángulo de foco |
| `light.areaWidth` | `2` | Ancho de área |
| `light.areaHeight` | `1` | Alto de área |
| `light.shadow` | `false` | Sombra de omni inicial |
| `light.style` | `"steady"` | Estilo |
| `light.speed` | `1` | Velocidad |
| `light.amount` | `0.5` | Intensidad de variación |
| `light.phase` | `0` | Fase |
| `light.flareOn` | `false` | Flare activo |
| `light.flareSize` | `72` | Tamaño de flare |
| `light.flareIntensity` | `1` | Intensidad de flare |

Son los valores observados del modelo o creación, no una lista exhaustiva de propiedades del Inspector o Runtime. Los campos heredados se documentan en el tipo base.

## Ciclo de vida

Los nodos registrados heredan metadatos comunes de señales de ciclo de vida. Consulta el [ciclo de vida](../../fundamentals/execution-order.md) para conocer activación, procesamiento y salida.

## Nodos relacionados

[Sky Light](skyLight.md), [Lightmass Importance Volume](lightmassImportanceVolume.md).

## Scripting: tipos declarados

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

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
