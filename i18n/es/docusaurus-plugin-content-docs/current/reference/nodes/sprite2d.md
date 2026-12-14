---
title: "Sprite2D"
sidebar_position: 42
---

Muestra una imagen en pantalla o un lienzo de píxeles editable. Proporciona textura o contenido; usa Sprite3D para una imagen en el mundo.

| Campo | Valor |
| --- | --- |
| Identificador de registro | `sprite2d` |
| Tipo base | [Node3D](node3d.md) |
| Categoría | Interfaz |

## Variantes

| Identificador | Propósito |
| --- | --- |
| `sprite2d` | Imagen en pantalla. |
| `paint` | Lienzo de píxeles 2D editable. |

## Campos declarados seleccionados

| Campo | Valor inicial | Propósito |
| --- | --- | --- |
| `props.image` | `""` | Recurso de imagen |
| `props.filter` | `"smooth"` | Filtro de textura |
| `props.flipX` | `false` | Inversión horizontal |
| `props.flipY` | `false` | Inversión vertical |
| `props.paintW` | `64` | Ancho de pintura |
| `props.paintH` | `64` | Alto de pintura |
| `props.layer` | `10` | Capa |

Son los valores observados del modelo o creación, no una lista exhaustiva de propiedades del Inspector o Runtime. Los campos heredados se documentan en el tipo base.

## Ciclo de vida

Los nodos registrados heredan metadatos comunes de señales de ciclo de vida. Consulta el [ciclo de vida](../../fundamentals/execution-order.md) para conocer activación, procesamiento y salida.

## Nodos relacionados

[Canvas (Sprite2D)](canvas.md), [Sprite3D](sprite3d.md).

## Scripting: tipos declarados

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface Sprite2DHandle extends NodeHandle {
  readonly type: 'sprite2d'
  image: ResourceRef<'textures'>
  spriteRegionId: string
  filter: 'smooth' | 'pixel'
  flipX: boolean
  flipY: boolean
  layer: number
}
interface Sprite2DNodeScriptHandle extends NodeScriptHandle, Sprite2DHandle {
  readonly type: 'sprite2d'
}
```

[NodeHandle](../api/node.md).
