---
title: "Unlock Steam Achievement"
sidebar_position: 134
---

Desbloquea un logro de Steam por su nombre de API. Comprueba success y error.

| Campo | Valor |
| --- | --- |
| Identificador | `steam.unlockAchievement` |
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
