---
title: "Sprite2D"
sidebar_position: 42
---

Displays a screen-space image or editable pixel canvas. Supply a texture or canvas content; use Sprite3D for an image in the world.

| Field | Value |
| --- | --- |
| Registry identifier | `sprite2d` |
| Base type | [Node3D](node3d.md) |
| Category | UI |

## Variants

| Identifier | Purpose |
| --- | --- |
| `sprite2d` | Screen-space image. |
| `paint` | Editable 2D pixel canvas. |

## Selected declared fields

| Field | Initial value | Purpose |
| --- | --- | --- |
| `props.image` | `""` | Image asset |
| `props.filter` | `"smooth"` | Texture filter |
| `props.flipX` | `false` | Horizontal flip |
| `props.flipY` | `false` | Vertical flip |
| `props.paintW` | `64` | Paint width |
| `props.paintH` | `64` | Paint height |
| `props.layer` | `10` | Layer |

These are the observed model or creation defaults, not an exhaustive Inspector or runtime property list. Inherited fields remain documented on the base type.

## Lifecycle

Registered nodes inherit the common lifecycle signal metadata. See [node lifecycle](../../fundamentals/execution-order.md) for activation, processing and exit order.

## Related nodes

[Canvas (Sprite2D)](canvas.md), [Sprite3D](sprite3d.md).

## Scripting: declared types

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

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
