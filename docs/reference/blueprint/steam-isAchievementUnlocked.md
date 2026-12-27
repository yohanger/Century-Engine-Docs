---
title: "Is Steam Achievement Unlocked"
sidebar_position: 135
---

Queries whether a Steam achievement is unlocked.

| Field | Value |
| --- | --- |
| Identifier | `steam.isAchievementUnlocked` |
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
