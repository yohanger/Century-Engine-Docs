---
title: "Gameplay Object"
sidebar_position: 27
---

Represents an interactable object associated with configured data records. Select the corresponding record and interaction configuration; this is not a generic rendering or physics node.

| Field | Value |
| --- | --- |
| Registry identifier | `gameplayObject` |
| Base type | [Node3D](node3d.md) |
| Category | Gameplay |

## Selected declared fields

| Field | Initial value | Purpose |
| --- | --- | --- |
| `props.recordKind` | `"items"` | Database kind |
| `props.recordId` | `1` | Record ID |
| `props.mode` | `"inventory"` | Interaction mode |
| `props.slot` | `"right"` | Slot |
| `props.reach` | `2.2` | Interaction reach |
| `props.showIndicator` | `true` | Indicator |

These are the observed model or creation defaults, not an exhaustive Inspector or runtime property list. Inherited fields remain documented on the base type.

## Lifecycle

Registered nodes inherit the common lifecycle signal metadata. See [node lifecycle](../../fundamentals/execution-order.md) for activation, processing and exit order.

## Related nodes

[Event](event.md), [Mesh3D](mesh.md).

## Scripting: declared types

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
interface GameplayObjectHandle extends NodeHandle {
  readonly type: 'gameplayObject'
  reach: number
  showIndicator: boolean
}
interface GameplayObjectNodeScriptHandle extends NodeScriptHandle, GameplayObjectHandle {
  readonly type: 'gameplayObject'
}
```

[NodeHandle](../api/node.md).
