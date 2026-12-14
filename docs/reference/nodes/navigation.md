---
title: "Navigation"
sidebar_position: 25
---

Bakes walkable samples and paths within a bounded region. Requires appropriate collision geometry or terrain. Rebake when inputs change; the green preview is a sampled NavGrid, not an exact continuous mesh.

| Field | Value |
| --- | --- |
| Registry identifier | `navigation` |
| Base type | [Node3D](node3d.md) |
| Category | Gameplay |

## Selected declared fields

| Field | Initial value | Purpose |
| --- | --- | --- |
| `props.runtimeGeneration` | `"modifiers"` | Runtime generation |
| `props.asset` | `""` | Baked asset |
| `scale` | `[20,6,20]` | Initial bounds |

These are the observed model or creation defaults, not an exhaustive Inspector or runtime property list. Inherited fields remain documented on the base type.

## Lifecycle

Registered nodes inherit the common lifecycle signal metadata. See [node lifecycle](../../fundamentals/execution-order.md) for activation, processing and exit order.

## Related nodes

[CharacterBody3D](characterbody3d.md), [Mesh3D](mesh.md), [Terrain](terrain.md).

## Scripting: declared types

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
interface NavigationHandle extends NodeHandle {
  readonly type: 'navigation'
}
interface NavigationNodeScriptHandle extends NodeScriptHandle, NavigationHandle {
  readonly type: 'navigation'
}
```

[NodeHandle](../api/node.md).
