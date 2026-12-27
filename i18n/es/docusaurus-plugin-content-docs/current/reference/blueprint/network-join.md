---
title: "Join Network Session"
sidebar_position: 118
---

Se une a una sesión de red en el endpoint indicado. Comprueba success y error.

| Campo | Valor |
| --- | --- |
| Identificador | `network.join` |
| Categoría | Network |
| Clase | `latent` |

## Pins de entrada

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `in` | `exec` | — |
| `endpoint` | `string` | `""` |

## Pins de salida

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `then` | `exec` | — |
| `success` | `boolean` | `false` |
| `error` | `string` | `""` |
| `value` | `json` | `null` |
