---
title: "Call Remote Procedure"
sidebar_position: 130
---

Calls a method published with exposeRpc on another peer.

| Field | Value |
| --- | --- |
| Identifier | `network.rpcTo` |
| Category | Network |
| Kind | `latent` |

## Input pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `in` | `exec` | — |
| `peer` | `string` | `""` |
| `node` | `string` | `""` |
| `name` | `string` | `""` |
| `args` | `array` | `[]` |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `then` | `exec` | — |
| `success` | `boolean` | `false` |
| `error` | `string` | `""` |
| `value` | `json` | `null` |
