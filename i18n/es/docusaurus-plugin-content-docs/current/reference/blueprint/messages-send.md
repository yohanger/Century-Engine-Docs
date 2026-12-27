---
title: "Send Chat Message"
sidebar_position: 148
---

Envía un mensaje a un chat, que se crea si no existe, y avisa al jugador si no lo está leyendo.

| Campo | Valor |
| --- | --- |
| Identificador | `messages.send` |
| Categoría | Messages |
| Clase | `effect` |

## Pins de entrada

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `in` | `exec` | — |
| `chat` | `string` | `""` |
| `text` | `string` | `""` |
| `key` | `string` | `""` |
| `name` | `string` | `""` |
| `avatar` | `asset:texture` | `""` |
| `fromPlayer` | `boolean` | `false` |
| `notify` | `boolean` | `true` |
| `image` | `asset:texture` | `""` |
| `video` | `asset:video` | `""` |

## Pins de salida

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `then` | `exec` | — |
