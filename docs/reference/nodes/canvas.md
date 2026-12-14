---
title: "Canvas (Sprite2D)"
sidebar_position: 39
---

Presents an interface with a reference resolution and presentation order. Configure UI content and presentation; it is neither a physical mesh nor a gameplay trigger.

| Field | Value |
| --- | --- |
| Registry identifier | `canvas` |
| Base type | [Node3D](node3d.md) |
| Category | UI |

## Variants

| Identifier | Purpose |
| --- | --- |
| `ui` | Custom interface. |

## Selected declared fields

| Field | Initial value | Purpose |
| --- | --- | --- |
| `props.layer` | `10` | Layer |
| `props.visible` | `true` | Visibility |
| `props.refW` | `1920` | Reference width |
| `props.refH` | `1080` | Reference height |
| `props.alpha` | `1` | Opacity |

These are the observed model or creation defaults, not an exhaustive Inspector or runtime property list. Inherited fields remain documented on the base type.

## Lifecycle

Registered nodes inherit the common lifecycle signal metadata. See [node lifecycle](../../fundamentals/execution-order.md) for activation, processing and exit order.

## Related nodes

[Sprite2D](sprite2d.md).

## Scripting: declared types

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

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
