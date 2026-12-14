---
title: "Terrain"
sidebar_position: 36
---

Creates and edits relief through terrain tools. The node provides hierarchy identity; its renderer is owned by the terrain authority. Respect terrain resolution and piece boundaries.

| Field | Value |
| --- | --- |
| Registry identifier | `terrain` |
| Base type | [Node](node.md) |
| Category | Environment |

**Creation:** use the specialized scene-link or terrain workflow, rather than assuming a generic node creation operation.

## Selected declared fields

| Field | Initial value | Purpose |
| --- | --- | --- |
| `props.affectNavigation` | `true` | Navigation participation |

These are the observed model or creation defaults, not an exhaustive Inspector or runtime property list. Inherited fields remain documented on the base type.

## Lifecycle

Registered nodes inherit the common lifecycle signal metadata. See [node lifecycle](../../fundamentals/execution-order.md) for activation, processing and exit order.

## Related nodes

[Road](road.md), [Nature](nature.md), [Navigation](navigation.md).

## Scripting: declared types

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
interface TerrainHandle extends NodeHandle {
  readonly type: 'terrain'
}
interface TerrainNodeScriptHandle extends NodeScriptHandle, TerrainHandle {
  readonly type: 'terrain'
}
```

[NodeHandle](../api/node.md).
