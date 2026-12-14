---
title: "Nature"
sidebar_position: 37
---

Places individual procedural vegetation or rocks. Choose a built-in variant and configure wind or shadows as supported. Distinct from foliage painted on terrain.

| Field | Value |
| --- | --- |
| Registry identifier | `nature` |
| Base type | [Node3D](node3d.md) |
| Category | Environment |

## Variants

| Identifier | Purpose |
| --- | --- |
| `grass` | Short grass clump. |
| `tallgrass` | Tall grass clump. |
| `flowers` | Flower clump. |
| `bush` | Low bush. |
| `pine` | Conifer tree. |
| `tree` | Broad tree. |
| `rock` | Decorative rock. |

## Selected declared fields

| Field | Initial value | Purpose |
| --- | --- | --- |
| `props.windSway` | `1` | Wind sway |

These are the observed model or creation defaults, not an exhaustive Inspector or runtime property list. Inherited fields remain documented on the base type.

## Lifecycle

Registered nodes inherit the common lifecycle signal metadata. See [node lifecycle](../../fundamentals/execution-order.md) for activation, processing and exit order.

## Related nodes

[Terrain](terrain.md).

## Scripting: declared types

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
interface NatureHandle extends NodeHandle {
  readonly type: 'nature'
  color: string
  castShadow: boolean
  windSway: number
}
interface NatureNodeScriptHandle extends NodeScriptHandle, NatureHandle {
  readonly type: 'nature'
}
```

[NodeHandle](../api/node.md).
