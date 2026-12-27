---
title: "Spawn Network Prefab"
sidebar_position: 131
---

Crea una instancia replicada de un prefab mediante un Network Spawner.

| Campo | Valor |
| --- | --- |
| Identificador | `network.spawn` |
| Categoría | Network |
| Clase | `latent` |

## Pins de entrada

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `in` | `exec` | — |
| `node` | `string` | `""` |
| `prefab` | `string` | `""` |
| `initialData` | `object` | `{}` |

## Pins de salida

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `then` | `exec` | — |
| `success` | `boolean` | `false` |
| `error` | `string` | `""` |
| `value` | `json` | `null` |
