---
title: "Join Network Session"
sidebar_position: 118
---

Joins a network session at the given endpoint. Check success and error.

| Field | Value |
| --- | --- |
| Identifier | `network.join` |
| Category | Network |
| Kind | `latent` |

## Input pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `in` | `exec` | — |
| `endpoint` | `string` | `""` |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `then` | `exec` | — |
| `success` | `boolean` | `false` |
| `error` | `string` | `""` |
| `value` | `json` | `null` |
