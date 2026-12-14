---
title: "Node"
sidebar_position: 2
---

Organizes logic, signals, scripts and children without a spatial transform. Use Node3D when the hierarchy needs a position in space.

| Field | Value |
| --- | --- |
| Registry identifier | `node` |
| Base type | None |
| Category | Structure |

## Selected declared fields

| Field | Initial value | Purpose |
| --- | --- | --- |
| `id` | `""` | Identity |
| `name` | `""` | Authored name |
| `parentId` | `null` | Parent identity |
| `active` | `true` | Activation |
| `visible` | `true` | Visibility |
| `open` | `true` | Editor expansion |
| `locked` | `false` | Editor lock |
| `groups` | `[]` | Group membership |
| `layers` | `[0]` | Layer IDs |
| `scriptIds` | `[]` | Attached script IDs |
| `props` | `{}` | Type-specific data |
| `tag` | `"Untagged"` | Legacy tag |

These are the observed model or creation defaults, not an exhaustive Inspector or runtime property list. Inherited fields remain documented on the base type.

## Lifecycle

Registered nodes inherit the common lifecycle signal metadata. See [node lifecycle](../../fundamentals/execution-order.md) for activation, processing and exit order.

Common signal metadata: `ready`, `tree_entered`, `tree_exiting`, `tree_exited`, and `animation_finished(clipName: string)` for the natural completion of a node-owned clip. A native signal descriptor does not imply that the node has an active clip or that a script is attached.

## Related nodes

[Node3D](node3d.md).

## Scripting: declared types

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
interface PlainNodeHandle extends NodeHandle {
  readonly type: 'node'
}
interface PlainNodeScriptHandle extends NodeScriptHandle, PlainNodeHandle {
  readonly type: 'node'
}
```

[NodeHandle](../api/node.md).
