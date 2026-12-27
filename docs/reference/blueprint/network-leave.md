---
title: "Leave Network Session"
sidebar_position: 119
---

Leaves the current network session.

| Field | Value |
| --- | --- |
| Identifier | `network.leave` |
| Category | Network |
| Kind | `latent` |

## Input pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `in` | `exec` | — |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `then` | `exec` | — |
| `success` | `boolean` | `false` |
| `error` | `string` | `""` |
| `value` | `json` | `null` |
