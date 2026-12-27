---
title: "Despawn Network Instance"
sidebar_position: 132
---

Removes a replicated instance from its Network Spawner.

| Field | Value |
| --- | --- |
| Identifier | `network.despawn` |
| Category | Network |
| Kind | `latent` |

## Input pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `in` | `exec` | — |
| `node` | `string` | `""` |
| `instance` | `string` | `""` |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `then` | `exec` | — |
| `success` | `boolean` | `false` |
| `error` | `string` | `""` |
| `value` | `json` | `null` |
