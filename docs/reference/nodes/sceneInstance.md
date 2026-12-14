---
title: "Scene instance"
sidebar_position: 4
---

Links another scene as a subtree. Edit linked content at its source; cyclic scene links are invalid.

| Field | Value |
| --- | --- |
| Registry identifier | `sceneInstance` |
| Base type | [Node3D](node3d.md) |
| Category | Structure |

**Creation:** use the specialized scene-link or terrain workflow, rather than assuming a generic node creation operation.

## Selected declared fields

| Field | Initial value | Purpose |
| --- | --- | --- |
| `props.sceneId` | `""` | Source scene identity |

These are the observed model or creation defaults, not an exhaustive Inspector or runtime property list. Inherited fields remain documented on the base type.

## Lifecycle

Registered nodes inherit the common lifecycle signal metadata. See [node lifecycle](../../fundamentals/execution-order.md) for activation, processing and exit order.

## Related nodes

[Node3D](node3d.md).

## Scripting: declared types

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
interface SceneInstanceHandle extends NodeHandle {
  readonly type: 'sceneInstance'
}
interface SceneInstanceNodeScriptHandle extends NodeScriptHandle, SceneInstanceHandle {
  readonly type: 'sceneInstance'
}
```

[NodeHandle](../api/node.md).
