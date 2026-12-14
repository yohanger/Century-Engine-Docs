---
title: "Event"
sidebar_position: 26
---

Defines a gameplay entity with pages, graphics, conditions and commands. Set page conditions and execution triggers; the graphic alone does not execute an event.

| Field | Value |
| --- | --- |
| Registry identifier | `event` |
| Base type | [Node3D](node3d.md) |
| Category | Gameplay |

## Selected declared fields

| Field | Initial value | Purpose |
| --- | --- | --- |
| `props.reach` | `1.2` | Interaction reach |
| `props.cameraId` | `""` | Optional camera |
| `props.participantId` | `""` | Participant |
| `props.pages` | `newPage(1)` | Page array; creation populates one page, not an empty array |

These are the observed model or creation defaults, not an exhaustive Inspector or runtime property list. Inherited fields remain documented on the base type.

## Lifecycle

Registered nodes inherit the common lifecycle signal metadata. See [node lifecycle](../../fundamentals/execution-order.md) for activation, processing and exit order.

## Related nodes

[Trigger](trigger.md), [Gameplay Object](gameplayObject.md).

## Scripting: declared types

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
interface EventNodeHandle extends NodeHandle {
  readonly type: 'event'
  getAnimationTree(selector?: string): AnimationTreeControls | undefined
}
interface EventNodeScriptHandle extends NodeScriptHandle, EventNodeHandle {
  readonly type: 'event'
}
```

[NodeHandle](../api/node.md), [AnimationTreeControls](../api/animation-tree-types.md).
