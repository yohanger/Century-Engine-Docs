---
title: "NPC"
sidebar_position: 46
---

Links a Database record with a scene body, its points and its battler. It is an agent controller, not the visible character: assign the body it drives.

| Field | Value |
| --- | --- |
| Registry identifier | `npc` |
| Base type | [Node3D](node3d.md) |
| Category | Gameplay |

## Selected declared fields

| Field | Initial value | Purpose |
| --- | --- | --- |
| `props.bodyNodeId` | `""` | Scene body it drives |
| `props.record` | `{"collection":"actors","id":0}` | Database record |
| `props.combat` | `"none"` | Combat participation |
| `props.points` | `{}` | Named points |

These are the observed model or creation defaults, not an exhaustive Inspector or runtime property list. Inherited fields remain documented on the base type.

## Lifecycle

Registered nodes inherit the common lifecycle signal metadata. See [node lifecycle](../../fundamentals/execution-order.md) for activation, processing and exit order.

## Related nodes

[Marker](marker.md), [Smart Object](smartObject.md), [CharacterBody3D](characterbody3d.md).
