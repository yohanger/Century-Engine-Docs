---
title: "Network Synchronizer"
sidebar_position: 50
---

Declares the replicated fields of its root object through a ReplicationConfig resource.

| Field | Value |
| --- | --- |
| Registry identifier | `networkSynchronizer` |
| Base type | [Node3D](node3d.md) |
| Category | Network |

## Selected declared fields

| Field | Initial value | Purpose |
| --- | --- | --- |
| `props.configId` | `""` | ReplicationConfig resource |

These are the observed model or creation defaults, not an exhaustive Inspector or runtime property list. Inherited fields remain documented on the base type.

## Lifecycle

Registered nodes inherit the common lifecycle signal metadata. See [node lifecycle](../../fundamentals/execution-order.md) for activation, processing and exit order.

## Related nodes

[Network Spawner](networkSpawner.md).
