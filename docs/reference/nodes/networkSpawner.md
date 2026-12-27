---
title: "Network Spawner"
sidebar_position: 49
---

Declares which prefabs can be replicated and the instance limit of the target container.

| Field | Value |
| --- | --- |
| Registry identifier | `networkSpawner` |
| Base type | [Node3D](node3d.md) |
| Category | Network |

## Selected declared fields

| Field | Initial value | Purpose |
| --- | --- | --- |
| `props.prefabCatalog` | `[]` | Replicable prefabs |
| `props.maxInstances` | `16` | Instance limit |

These are the observed model or creation defaults, not an exhaustive Inspector or runtime property list. Inherited fields remain documented on the base type.

## Lifecycle

Registered nodes inherit the common lifecycle signal metadata. See [node lifecycle](../../fundamentals/execution-order.md) for activation, processing and exit order.

## Related nodes

[Network Synchronizer](networkSynchronizer.md).
