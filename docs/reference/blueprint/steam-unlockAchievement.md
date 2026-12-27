---
title: "Unlock Steam Achievement"
sidebar_position: 134
---

Unlocks a Steam achievement by its API name. Check success and error.

| Field | Value |
| --- | --- |
| Identifier | `steam.unlockAchievement` |
| Category | Steam |
| Kind | `latent` |

## Input pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `in` | `exec` | — |
| `apiName` | `string` | `""` |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `then` | `exec` | — |
| `success` | `boolean` | `false` |
| `unlocked` | `boolean` | `false` |
| `error` | `string` | `""` |
