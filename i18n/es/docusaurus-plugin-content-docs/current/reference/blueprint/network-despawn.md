---
title: "Despawn Network Instance"
sidebar_position: 132
---

Retira una instancia replicada de su Network Spawner.

| Campo | Valor |
| --- | --- |
| Identificador | `network.despawn` |
| Categoría | Network |
| Clase | `latent` |

## Pins de entrada

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `in` | `exec` | — |
| `node` | `string` | `""` |
| `instance` | `string` | `""` |

## Pins de salida

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `then` | `exec` | — |
| `success` | `boolean` | `false` |
| `error` | `string` | `""` |
| `value` | `json` | `null` |
