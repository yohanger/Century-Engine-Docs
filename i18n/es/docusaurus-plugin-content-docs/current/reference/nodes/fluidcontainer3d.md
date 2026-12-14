---
title: "Fluid container"
sidebar_position: 35
---

Representa un recipiente y su contenido líquido. Configura dimensiones y volumen de llenado; se destina a líquido contenido, no a océanos ni agua de terreno.

| Campo | Valor |
| --- | --- |
| Identificador de registro | `fluidcontainer3d` |
| Tipo base | [Node3D](node3d.md) |
| Categoría | Entorno |

## Variantes

| Identificador | Propósito |
| --- | --- |
| `cup` | Taza cilíndrica pequeña. |
| `bottle` | Botella cilíndrica alta. |
| `tank` | Depósito rectangular. |

## Campos declarados seleccionados

| Campo | Valor inicial | Propósito |
| --- | --- | --- |
| `props.liquidContainer.enabled` | `true` | Activación |
| `props.liquidContainer.simulation` | `"particles"` | Simulación |
| `props.liquidContainer.quality` | `"balanced"` | Calidad |
| `props.liquidContainer.liquidId` | `"water"` | Identidad de líquido |
| `props.liquidContainer.pourRate` | `0.5` | Caudal |
| `props.liquidContainer.closed` | `false` | Cerrado |
| `props.liquidContainer.showVessel` | `true` | Visibilidad del recipiente |
| `props.liquidContainer.vessel` | `"cup"` | Variante taza |
| `props.liquidContainer.shape` | `"cylinder"` | Interior de taza |
| `props.liquidContainer.size` | `[0.08,0.1,0.08]` | Dimensiones de taza |
| `props.liquidContainer.initialM3` | `0.00025` | Volumen inicial taza m³ |

Son los valores observados del modelo o creación, no una lista exhaustiva de propiedades del Inspector o Runtime. Los campos heredados se documentan en el tipo base.

## Ciclo de vida

Los nodos registrados heredan metadatos comunes de señales de ciclo de vida. Consulta el [ciclo de vida](../../fundamentals/execution-order.md) para conocer activación, procesamiento y salida.

## Nodos relacionados

[Water](water.md).

## Scripting: tipos declarados

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface FluidContainer3DHandle extends NodeHandle {
  readonly type: 'fluidcontainer3d'
  liquidShape: "cylinder" | "box"
  liquidSize: Vec3
}
interface FluidContainer3DNodeScriptHandle extends NodeScriptHandle, FluidContainer3DHandle {
  readonly type: 'fluidcontainer3d'
}
```

[NodeHandle](../api/node.md).
