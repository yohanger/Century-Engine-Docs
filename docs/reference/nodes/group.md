---
title: "Spatial group"
sidebar_position: 10
---

Legacy spatial grouping preserved for existing scenes. Use Node3D for new spatial hierarchies, or editorial groups for organization.

| Field | Value |
| --- | --- |
| Registry identifier | `group` |
| Base type | [Node3D](node3d.md) |
| Category | Structure |

**Compatibility:** this type has `creatable: false`. Do not use it as a normal Add Node entry for new scenes.

## Selected declared fields

| Field | Initial value | Purpose |
| --- | --- | --- |
| `collision` | `false` | Compatibility group |

These are the observed model or creation defaults, not an exhaustive Inspector or runtime property list. Inherited fields remain documented on the base type.

## Lifecycle

Registered nodes inherit the common lifecycle signal metadata. See [node lifecycle](../../fundamentals/execution-order.md) for activation, processing and exit order.

## Related nodes

[Node3D](node3d.md).

## Scripting: declared types

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
interface GroupHandle extends NodeHandle {
  readonly type: 'group'
}
interface GroupNodeScriptHandle extends NodeScriptHandle, GroupHandle {
  readonly type: 'group'
}
```

[NodeHandle](../api/node.md).
