---
title: "Unlock Achievement"
sidebar_position: 136
---

Desbloquea un logro del proyecto. La salida steam informa de su resultado en Steam.

| Campo | Valor |
| --- | --- |
| Identificador | `achievement.unlock` |
| Categoría | Achievements |
| Clase | `latent` |

## Pins de entrada

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `in` | `exec` | — |
| `achievementId` | `string` | `""` |

## Pins de salida

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `then` | `exec` | — |
| `success` | `boolean` | `false` |
| `unlocked` | `boolean` | `false` |
| `error` | `string` | `""` |
| `steam` | `string` | `""` |
