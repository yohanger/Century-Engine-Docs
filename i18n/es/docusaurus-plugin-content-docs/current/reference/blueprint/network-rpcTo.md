---
title: "Call Remote Procedure"
sidebar_position: 130
---

Llama en otro participante a un método publicado con exposeRpc.

| Campo | Valor |
| --- | --- |
| Identificador | `network.rpcTo` |
| Categoría | Network |
| Clase | `latent` |

## Pins de entrada

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `in` | `exec` | — |
| `peer` | `string` | `""` |
| `node` | `string` | `""` |
| `name` | `string` | `""` |
| `args` | `array` | `[]` |

## Pins de salida

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `then` | `exec` | — |
| `success` | `boolean` | `false` |
| `error` | `string` | `""` |
| `value` | `json` | `null` |
