---
title: "Critter cluster"
sidebar_position: 41
---

Distributes small visual animals with configurable movement and distribution. It does not replace a general CharacterBody3D controller.

| Field | Value |
| --- | --- |
| Registry identifier | `critters` |
| Base type | [Node3D](node3d.md) |
| Category | Gameplay |

## Selected declared fields

| Field | Initial value | Purpose |
| --- | --- | --- |
| `props.species` | `"firefly"` | Species |
| `props.count` | `40` | Population |
| `props.radius` | `8` | Habitat radius |
| `props.minHeight` | `0.5` | Minimum height |
| `props.maxHeight` | `2.6` | Maximum height |
| `props.speed` | `0.55` | Speed |
| `props.blink` | `3.2` | Blink period |
| `props.sync` | `0.45` | Synchronization |
| `props.brightness` | `1` | Brightness |
| `props.size` | `1` | Size |
| `props.color` | `"#c9ff4f"` | Color |

These are the observed model or creation defaults, not an exhaustive Inspector or runtime property list. Inherited fields remain documented on the base type.

## Lifecycle

Registered nodes inherit the common lifecycle signal metadata. See [node lifecycle](../../fundamentals/execution-order.md) for activation, processing and exit order.

## Related nodes

[Nature](nature.md), [CharacterBody3D](characterbody3d.md).

## Scripting: declared types

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
interface CrittersHandle extends NodeHandle {
  readonly type: 'critters'
  count: number
  radius: number
  minHeight: number
  maxHeight: number
  speed: number
  blink: number
  sync: number
  brightness: number
  size: number
  color: string
}
interface CrittersNodeScriptHandle extends NodeScriptHandle, CrittersHandle {
  readonly type: 'critters'
}
```

[NodeHandle](../api/node.md).
