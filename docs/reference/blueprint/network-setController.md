---
title: "Set Node Controller"
sidebar_position: 128
---

Assigns the peer that controls a node.

| Field | Value |
| --- | --- |
| Identifier | `network.setController` |
| Category | Network |
| Kind | `latent` |

## Input pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `in` | `exec` | — |
| `node` | `string` | `""` |
| `peer` | `string` | `""` |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `then` | `exec` | — |
| `success` | `boolean` | `false` |
| `error` | `string` | `""` |
| `value` | `json` | `null` |
