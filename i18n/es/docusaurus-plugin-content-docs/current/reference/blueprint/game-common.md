---
title: "Call Common Event"
sidebar_position: 107
---

Invoca un evento común mediante el host, pasa la señal de cancelación y espera la llamada.

| Campo | Valor |
| --- | --- |
| Identificador | `game.common` |
| Categoría | Gameplay |
| Clase | `latent` |

## Pins de entrada

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `in` | `exec` | — |
| `event` | `string` | `""` |

## Pins de salida

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `then` | `exec` | — |
