---
title: "Is Steam Achievement Unlocked"
sidebar_position: 135
---

Consulta si un logro de Steam está desbloqueado.

| Campo | Valor |
| --- | --- |
| Identificador | `steam.isAchievementUnlocked` |
| Categoría | Steam |
| Clase | `latent` |

## Pins de entrada

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `in` | `exec` | — |
| `apiName` | `string` | `""` |

## Pins de salida

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `then` | `exec` | — |
| `success` | `boolean` | `false` |
| `unlocked` | `boolean` | `false` |
| `error` | `string` | `""` |
