---
title: "Spawn"
sidebar_position: 20
---

Represents a spawn location consumed by a corresponding spawn system, not a character controller. The node is retained for reading existing projects; it is not offered for new creation.

| Field | Value |
| --- | --- |
| Registry identifier | `spawn` |
| Base type | [Node3D](node3d.md) |
| Category | Gameplay |

**Compatibility:** this type has `creatable: false`. Do not use it as a normal Add Node entry for new scenes.

## Selected declared fields

| Field | Initial value | Purpose |
| --- | --- | --- |
| `props.tag` | `"player"` | Spawn tag |

These are the observed model or creation defaults, not an exhaustive Inspector or runtime property list. Inherited fields remain documented on the base type.

## Lifecycle

Registered nodes inherit the common lifecycle signal metadata. See [node lifecycle](../../fundamentals/execution-order.md) for activation, processing and exit order.

## Related nodes

[CharacterBody3D](characterbody3d.md), [Node3D](node3d.md).

## Scripting: declared types

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
interface SpawnHandle extends NodeHandle {
  readonly type: 'spawn'
  spawnTag: string
}
interface SpawnNodeScriptHandle extends NodeScriptHandle, SpawnHandle {
  readonly type: 'spawn'
}
```

[NodeHandle](../api/node.md).
