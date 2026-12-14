---
title: "Trigger"
sidebar_position: 23
---

Runs configured actions when spatial conditions such as entering, leaving or looking are met. Configure its region, conditions and actions; it is gameplay-oriented rather than an Area3D sensor.

| Field | Value |
| --- | --- |
| Registry identifier | `trigger` |
| Base type | [Node3D](node3d.md) |
| Category | Gameplay |

## Selected declared fields

| Field | Initial value | Purpose |
| --- | --- | --- |
| `props.tag` | `"zona"` | Tag |
| `props.onEnter` | `""` | Entry event |
| `props.onExit` | `""` | Exit event |
| `props.look` | `false` | Look detection |
| `props.lookDistance` | `3` | Look distance |
| `props.onLook` | `""` | Look event |
| `props.onLookEnd` | `""` | Look end event |
| `scale` | `[4,3,4]` | Initial volume |

These are the observed model or creation defaults, not an exhaustive Inspector or runtime property list. Inherited fields remain documented on the base type.

## Lifecycle

Registered nodes inherit the common lifecycle signal metadata. See [node lifecycle](../../fundamentals/execution-order.md) for activation, processing and exit order.

## Related nodes

[Area3D](area3d.md), [Event](event.md).

## Scripting: declared types

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
interface TriggerHandle extends NodeHandle {
  readonly type: 'trigger'
  triggerTag: string
  look: boolean
  lookDistance: number
}
interface TriggerNodeScriptHandle extends NodeScriptHandle, TriggerHandle {
  readonly type: 'trigger'
}
```

[NodeHandle](../api/node.md).
