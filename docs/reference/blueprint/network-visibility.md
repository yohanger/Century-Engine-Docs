---
title: "Set Peer Visibility"
sidebar_position: 129
---

Sets whether a synchronized node is visible to a peer.

| Field | Value |
| --- | --- |
| Identifier | `network.visibility` |
| Category | Network |
| Kind | `latent` |

## Input pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `in` | `exec` | — |
| `node` | `string` | `""` |
| `peer` | `string` | `""` |
| `visible` | `boolean` | `true` |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `then` | `exec` | — |
| `success` | `boolean` | `false` |
| `error` | `string` | `""` |
| `value` | `json` | `null` |
