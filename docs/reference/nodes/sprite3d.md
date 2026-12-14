---
title: "Sprite3D"
sidebar_position: 43
---

Displays a flat image or pixel canvas in the 3D world. Configure texture, canvas and orientation; it is not volumetric geometry.

| Field | Value |
| --- | --- |
| Registry identifier | `sprite3d` |
| Base type | [Node3D](node3d.md) |
| Category | Rendering |

## Variants

| Identifier | Purpose |
| --- | --- |
| `sprite3d` | World-space image. |
| `paint` | Editable 3D pixel canvas. |

## Selected declared fields

| Field | Initial value | Purpose |
| --- | --- | --- |
| `props.image` | `""` | Image asset |
| `props.filter` | `"smooth"` | Texture filter |
| `props.flipX` | `false` | Horizontal flip |
| `props.flipY` | `false` | Vertical flip |
| `props.paintW` | `64` | Paint width |
| `props.paintH` | `64` | Paint height |
| `props.pixelSize` | `0.01` | World units per pixel |
| `props.billboard` | `"none"` | Billboard mode |
| `props.doubleSided` | `true` | Two sides |
| `props.unshaded` | `true` | Unshaded |
| `props.alphaCut` | `0.05` | Alpha threshold |
| `props.pivotX` | `0.5` | Horizontal pivot |
| `props.pivotY` | `1` | Vertical pivot |

These are the observed model or creation defaults, not an exhaustive Inspector or runtime property list. Inherited fields remain documented on the base type.

## Lifecycle

Registered nodes inherit the common lifecycle signal metadata. See [node lifecycle](../../fundamentals/execution-order.md) for activation, processing and exit order.

## Related nodes

[Sprite2D](sprite2d.md), [Mesh3D](mesh.md).

## Scripting: declared types

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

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
