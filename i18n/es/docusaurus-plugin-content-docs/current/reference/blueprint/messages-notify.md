---
title: "Show Phone Notification"
sidebar_position: 149
---

Muestra una notificación del móvil. Varias seguidas esperan su turno.

| Campo | Valor |
| --- | --- |
| Identificador | `messages.notify` |
| Categoría | Messages |
| Clase | `effect` |

## Pins de entrada

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `in` | `exec` | — |
| `title` | `string` | `""` |
| `text` | `string` | `""` |
| `titleKey` | `string` | `""` |
| `key` | `string` | `""` |
| `avatar` | `asset:texture` | `""` |
| `seconds` | `number` | `4` |

## Pins de salida

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `then` | `exec` | — |
