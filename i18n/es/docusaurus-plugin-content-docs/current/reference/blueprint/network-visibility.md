---
title: "Set Peer Visibility"
sidebar_position: 129
---

Define si un nodo sincronizado es visible para un participante.

| Campo | Valor |
| --- | --- |
| Identificador | `network.visibility` |
| Categoría | Network |
| Clase | `latent` |

## Pins de entrada

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `in` | `exec` | — |
| `node` | `string` | `""` |
| `peer` | `string` | `""` |
| `visible` | `boolean` | `true` |

## Pins de salida

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `then` | `exec` | — |
| `success` | `boolean` | `false` |
| `error` | `string` | `""` |
| `value` | `json` | `null` |
