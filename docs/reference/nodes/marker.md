---
title: "Marker"
sidebar_position: 48
---

Scene anchor with a logical key, used for NPC points, routes and cameras. It has no geometry or collision in the game.

| Field | Value |
| --- | --- |
| Registry identifier | `marker` |
| Base type | [Node3D](node3d.md) |
| Category | Structure |

## Selected declared fields

| Field | Initial value | Purpose |
| --- | --- | --- |
| `props.key` | `""` | Logical key |

These are the observed model or creation defaults, not an exhaustive Inspector or runtime property list. Inherited fields remain documented on the base type.

## Lifecycle

Registered nodes inherit the common lifecycle signal metadata. See [node lifecycle](../../fundamentals/execution-order.md) for activation, processing and exit order.

## Related nodes

[NPC](npc.md), [Camera](camera.md).
