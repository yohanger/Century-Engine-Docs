---
title: "Unlock Achievement"
sidebar_position: 136
---

Unlocks a project achievement. The steam output reports its Steam result.

| Field | Value |
| --- | --- |
| Identifier | `achievement.unlock` |
| Category | Achievements |
| Kind | `latent` |

## Input pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `in` | `exec` | — |
| `achievementId` | `string` | `""` |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `then` | `exec` | — |
| `success` | `boolean` | `false` |
| `unlocked` | `boolean` | `false` |
| `error` | `string` | `""` |
| `steam` | `string` | `""` |
