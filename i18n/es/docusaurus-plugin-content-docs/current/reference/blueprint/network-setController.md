---
title: "Set Node Controller"
sidebar_position: 128
---

Asigna el participante que controla un nodo.

| Campo | Valor |
| --- | --- |
| Identificador | `network.setController` |
| Categoría | Network |
| Clase | `latent` |

## Pins de entrada

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `in` | `exec` | — |
| `node` | `string` | `""` |
| `peer` | `string` | `""` |

## Pins de salida

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `then` | `exec` | — |
| `success` | `boolean` | `false` |
| `error` | `string` | `""` |
| `value` | `json` | `null` |
