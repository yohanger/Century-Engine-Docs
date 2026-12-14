---
title: "Sprite3D"
sidebar_position: 43
---

Muestra una imagen plana o lienzo de píxeles en el mundo 3D. Configura textura, lienzo y orientación; no es geometría volumétrica.

| Campo | Valor |
| --- | --- |
| Identificador de registro | `sprite3d` |
| Tipo base | [Node3D](node3d.md) |
| Categoría | Renderizado |

## Variantes

| Identificador | Propósito |
| --- | --- |
| `sprite3d` | Imagen en el mundo. |
| `paint` | Lienzo de píxeles 3D editable. |

## Campos declarados seleccionados

| Campo | Valor inicial | Propósito |
| --- | --- | --- |
| `props.image` | `""` | Recurso de imagen |
| `props.filter` | `"smooth"` | Filtro de textura |
| `props.flipX` | `false` | Inversión horizontal |
| `props.flipY` | `false` | Inversión vertical |
| `props.paintW` | `64` | Ancho de pintura |
| `props.paintH` | `64` | Alto de pintura |
| `props.pixelSize` | `0.01` | Unidades por píxel |
| `props.billboard` | `"none"` | Modo billboard |
| `props.doubleSided` | `true` | Doble cara |
| `props.unshaded` | `true` | Sin iluminación |
| `props.alphaCut` | `0.05` | Umbral alfa |
| `props.pivotX` | `0.5` | Pivote horizontal |
| `props.pivotY` | `1` | Pivote vertical |

Son los valores observados del modelo o creación, no una lista exhaustiva de propiedades del Inspector o Runtime. Los campos heredados se documentan en el tipo base.

## Ciclo de vida

Los nodos registrados heredan metadatos comunes de señales de ciclo de vida. Consulta el [ciclo de vida](../../fundamentals/execution-order.md) para conocer activación, procesamiento y salida.

## Nodos relacionados

[Sprite2D](sprite2d.md), [Mesh3D](mesh.md).

## Scripting: tipos declarados

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface Sprite3DHandle extends NodeHandle {
  readonly type: 'sprite3d'
  image: ResourceRef<'textures'>
  spriteRegionId: string
  filter: 'smooth' | 'pixel'
  flipX: boolean
  flipY: boolean
  pixelSize: number
  billboard: 'none' | 'y' | 'full'
  doubleSided: boolean
  unshaded: boolean
  alphaCut: number
  pivotX: number
  pivotY: number
  color: string
}
interface Sprite3DNodeScriptHandle extends NodeScriptHandle, Sprite3DHandle {
  readonly type: 'sprite3d'
}
```

[NodeHandle](../api/node.md).
