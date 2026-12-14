---
title: "Widget"
sidebar_position: 40
---

Presents one or more reusable Widget resources in screen or world space. Add an entry with a .widget resource and configure camera, presentation space and input.

| Field | Value |
| --- | --- |
| Registry identifier | `widget` |
| Base type | [Node3D](node3d.md) |
| Category | UI |

## Variants

| Identifier | Purpose |
| --- | --- |
| `widget` | Reusable Widget resources with independent instances. |

## Selected declared fields

| Field | Initial value | Purpose |
| --- | --- | --- |
| `props.cameraMode` | `"active"` | Camera target |
| `props.cameraId` | `""` | Camera ID |
| `props.space` | `"screen"` | Presentation space |
| `props.visible` | `true` | Visibility |
| `props.opacity` | `1` | Opacity |
| `props.entries` | `[]` | Resource entries |

These are the observed model or creation defaults, not an exhaustive Inspector or runtime property list. Inherited fields remain documented on the base type.

## Lifecycle

Registered nodes inherit the common lifecycle signal metadata. See [node lifecycle](../../fundamentals/execution-order.md) for activation, processing and exit order.

## Related nodes

[Node3D](node3d.md), [Camera](camera.md), [Canvas (Sprite2D)](canvas.md).

## Scripting

The inspected declaration has no dedicated WidgetNodeHandle. The declared API uses instances obtained through `game.ui.widgetEntry(nodeId, entryId)`; see [UiApi](../api/ui.md) and [WidgetInstance](../api/widget-instance.md).
