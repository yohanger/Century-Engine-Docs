---
title: "Canvas (Sprite2D)"
sidebar_position: 39
---

Presenta una interfaz con resolución de referencia y orden de presentación. Configura contenido y presentación UI; no es malla física ni disparador.

| Campo | Valor |
| --- | --- |
| Identificador de registro | `canvas` |
| Tipo base | [Node3D](node3d.md) |
| Categoría | Interfaz |

## Variantes

| Identificador | Propósito |
| --- | --- |
| `ui` | Interfaz propia. |

## Campos declarados seleccionados

| Campo | Valor inicial | Propósito |
| --- | --- | --- |
| `props.layer` | `10` | Capa |
| `props.visible` | `true` | Visibilidad |
| `props.refW` | `1920` | Ancho de referencia |
| `props.refH` | `1080` | Alto de referencia |
| `props.alpha` | `1` | Opacidad |

Son los valores observados del modelo o creación, no una lista exhaustiva de propiedades del Inspector o Runtime. Los campos heredados se documentan en el tipo base.

## Ciclo de vida

Los nodos registrados heredan metadatos comunes de señales de ciclo de vida. Consulta el [ciclo de vida](../../fundamentals/execution-order.md) para conocer activación, procesamiento y salida.

## Nodos relacionados

[Sprite2D](sprite2d.md).

## Scripting: tipos declarados

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface CanvasNodeHandle extends NodeHandle {
  readonly type: 'canvas'
  layer: number
  canvasVisible: boolean
  refW: number
  refH: number
  alpha: number
}
interface CanvasNodeScriptHandle extends NodeScriptHandle, CanvasNodeHandle {
  readonly type: 'canvas'
}
```

[NodeHandle](../api/node.md).
