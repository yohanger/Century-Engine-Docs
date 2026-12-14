---
title: "Road"
sidebar_position: 33
---

Crea una superficie de carretera a partir de puntos de control editables. Proporciona una ruta válida y ajusta ancho y recorrido en el editor de carreteras.

| Campo | Valor |
| --- | --- |
| Identificador de registro | `road` |
| Tipo base | [Node3D](node3d.md) |
| Categoría | Geometría |

## Variantes

| Identificador | Propósito |
| --- | --- |
| `road` | Recorrido de carretera editable. |

## Campos declarados seleccionados

| Campo | Valor inicial | Propósito |
| --- | --- | --- |
| `props.points` | `[[-12,0,0],[0,0,0],[12,0,0]]` | Puntos de control |
| `props.pw` | `[1,1,1]` | Ancho por punto |
| `props.closed` | `false` | Cerrado |
| `props.smooth` | `true` | Suave |
| `props.width` | `7` | Ancho |
| `props.lanes` | `2` | Carriles |
| `props.thickness` | `0.3` | Grosor |
| `props.conform` | `true` | Adaptación al terreno |
| `props.crossSlope` | `true` | Pendiente transversal |
| `props.smoothing` | `3` | Suavizado |
| `props.lift` | `0.05` | Elevación |
| `props.step` | `1` | Paso |
| `props.sidewalks` | `false` | Aceras |
| `props.sideWidth` | `1.6` | Ancho de acera |
| `props.curbHeight` | `0.15` | Altura del bordillo |
| `props.sideLeft` | `true` | Lado izquierdo |
| `props.sideRight` | `true` | Lado derecho |
| `props.centerStyle` | `"double"` | Marca central |
| `props.laneStyle` | `"dashed"` | Marca de carril |
| `props.edgeLines` | `true` | Líneas de borde |
| `props.edgeInset` | `0.25` | Margen de borde |
| `props.markWidth` | `0.15` | Ancho de marca |
| `props.markGap` | `0.12` | Separación |
| `props.dashLen` | `3` | Longitud de trazo |
| `props.dashGap` | `5` | Separación de trazo |
| `props.markMode` | `"paint"` | Modo de marca |
| `props.markHeight` | `0.08` | Altura de marca |

Son los valores observados del modelo o creación, no una lista exhaustiva de propiedades del Inspector o Runtime. Los campos heredados se documentan en el tipo base.

## Ciclo de vida

Los nodos registrados heredan metadatos comunes de señales de ciclo de vida. Consulta el [ciclo de vida](../../fundamentals/execution-order.md) para conocer activación, procesamiento y salida.

## Nodos relacionados

[Terrain](terrain.md), [Navigation](navigation.md).

## Scripting: tipos declarados

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface RoadHandle extends NodeHandle {
  readonly type: 'road'
  readonly materialSlots: string[]
  getMaterial(slot: 'asphalt' | 'center' | 'lanes' | 'side'): string
  setMaterial(slot: 'asphalt' | 'center' | 'lanes' | 'side', material: ResourceRef<'materials'>): void
  asphaltColor: string
  asphaltRoughness: number
  centerColor: string
  centerRoughness: number
  centerEmissive: number
  lanesColor: string
  lanesRoughness: number
  lanesEmissive: number
  sideColor: string
  sideRoughness: number
}
interface RoadNodeScriptHandle extends NodeScriptHandle, RoadHandle {
  readonly type: 'road'
}
```

[NodeHandle](../api/node.md).
