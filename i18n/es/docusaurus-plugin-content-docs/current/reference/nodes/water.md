---
title: "Water"
sidebar_position: 34
---

Representa superficies de agua: gotero, océano, lago, estanque, río o charco. Configura forma y parámetros; una superficie no es un recipiente FluidContainer3D.

| Campo | Valor |
| --- | --- |
| Identificador de registro | `water` |
| Tipo base | [Node3D](node3d.md) |
| Categoría | Entorno |

## Variantes

| Identificador | Propósito |
| --- | --- |
| `ocean` | Superficie oceánica extensa. |
| `rect` | Lago o piscina rectangular. |
| `circle` | Estanque circular con radio. |
| `river` | Río definido por recorrido y ancho. |
| `drip` | Plano de agua quieta con gotas que caen; no se nada. Es la variante inicial al añadir Water. |
| `puddle` | Lámina visual de contorno irregular: refleja y hace ondas, pero nada flota ni se nada en ella. |

## Campos declarados seleccionados

| Campo | Valor inicial | Propósito |
| --- | --- | --- |
| `props.shape` | `"ocean"` | Forma |
| `props.size` | `4000` | Lado del océano |
| `props.width` | `40` | Ancho rectangular |
| `props.length` | `40` | Largo rectangular |
| `props.radius` | `20` | Radio circular |
| `props.riverWidth` | `8` | Ancho de río |
| `props.points` | `[[-20,0,0],[0,0,0],[20,0,0]]` | Puntos de control del río |
| `props.closed` | `false` | Trayecto cerrado |
| `props.smooth` | `true` | Trayecto suavizado |
| `props.res` | `1.5` | Tamaño de celda |
| `props.flowSpeed` | `0` | Velocidad de corriente m/s |
| `props.flowDir` | `0` | Dirección de corriente en grados |

Son los valores observados del modelo o creación, no una lista exhaustiva de propiedades del Inspector o Runtime. Los campos heredados se documentan en el tipo base.

## Ciclo de vida

Los nodos registrados heredan metadatos comunes de señales de ciclo de vida. Consulta el [ciclo de vida](../../fundamentals/execution-order.md) para conocer activación, procesamiento y salida.

## Nodos relacionados

[Fluid container](fluidcontainer3d.md).

## Scripting: tipos declarados

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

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
