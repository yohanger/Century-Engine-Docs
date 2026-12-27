---
title: "Cloud"
sidebar_position: 45
---

Dibuja un único cielo de nubes con volumen, movido por el viento común de la escena, con rayos solo en tormenta. Se dibuja sobre SkyMap y no lo sustituye; la posición del nodo no influye.

| Campo | Valor |
| --- | --- |
| Identificador de registro | `cloud` |
| Tipo base | [Node3D](node3d.md) |
| Categoría | Entorno |

## Campos declarados seleccionados

| Campo | Valor inicial | Propósito |
| --- | --- | --- |
| `props.mode` | `"world"` | Seguir el clima de la escena o fijar un fenómeno |
| `props.coverage` | `0` | Ajuste de cobertura, de -1 a 1 |
| `props.density` | `1` | Densidad, de 0,1 a 3 |
| `props.scale` | `1` | Tamaño de las nubes, de 0,25 a 4 |
| `props.altitude` | `900` | Altura en metros, de 200 a 4000 |
| `props.speed` | `1` | Velocidad, de 0 a 10 |
| `props.highClouds` | `0.5` | Nubes altas, de 0 a 1 |
| `props.color` | `"#ffffff"` | Color iluminado |
| `props.shadowColor` | `"#6d7889"` | Color en sombra |
| `props.lightning` | `true` | Rayos en tormenta |
| `props.quality` | `"medium"` | low, medium o high |

Son los valores observados del modelo o creación, no una lista exhaustiva de propiedades del Inspector o Runtime. Los campos heredados se documentan en el tipo base.

## Ciclo de vida

Los nodos registrados heredan metadatos comunes de señales de ciclo de vida. Consulta el [ciclo de vida](../../fundamentals/execution-order.md) para conocer activación, procesamiento y salida.

## Nodos relacionados

[SkyMap](skyMap.md), [Sky Light](skyLight.md).

## Scripting: tipos declarados

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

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
