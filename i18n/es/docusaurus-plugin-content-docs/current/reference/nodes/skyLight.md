---
title: "Sky Light"
sidebar_position: 16
---

Proporciona iluminación ambiental desde un cubemap o SkyMap. Selecciona fuente e intensidad; no sustituye las luces directas ni define por sí sola el cielo.

| Campo | Valor |
| --- | --- |
| Identificador de registro | `skyLight` |
| Tipo base | [Node3D](node3d.md) |
| Categoría | Renderizado |

## Campos declarados seleccionados

| Campo | Valor inicial | Propósito |
| --- | --- | --- |
| `props.source` | `"SpecifiedCubemap"` | Fuente ambiental |
| `props.skyMapId` | `""` | Referencia SkyMap |
| `props.assetId` | `""` | Referencia asset |
| `props.intensity` | `1` | Intensidad |
| `props.lowerHemisphereBlack` | `true` | Hemisferio inferior |
| `props.captureDistance` | `10` | Distancia de captura |

Son los valores observados del modelo o creación, no una lista exhaustiva de propiedades del Inspector o Runtime. Los campos heredados se documentan en el tipo base.

## Ciclo de vida

Los nodos registrados heredan metadatos comunes de señales de ciclo de vida. Consulta el [ciclo de vida](../../fundamentals/execution-order.md) para conocer activación, procesamiento y salida.

## Nodos relacionados

[SkyMap](skyMap.md), [Light](light.md).

## Scripting: tipos declarados

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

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
