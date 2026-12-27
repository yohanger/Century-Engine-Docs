---
title: "Spawn Network Prefab"
sidebar_position: 131
---

Creates a replicated prefab instance through a Network Spawner.

| Field | Value |
| --- | --- |
| Identifier | `network.spawn` |
| Category | Network |
| Kind | `latent` |

## Input pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `in` | `exec` | — |
| `node` | `string` | `""` |
| `prefab` | `string` | `""` |
| `initialData` | `object` | `{}` |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `then` | `exec` | — |
| `success` | `boolean` | `false` |
| `error` | `string` | `""` |
| `value` | `json` | `null` |
