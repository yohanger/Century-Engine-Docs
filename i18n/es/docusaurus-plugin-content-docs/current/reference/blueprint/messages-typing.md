---
title: "Set Chat Typing"
sidebar_position: 152
---

Muestra u oculta «Escribiendo…» en un chat.

| Campo | Valor |
| --- | --- |
| Identificador | `messages.typing` |
| Categoría | Messages |
| Clase | `effect` |

## Pins de entrada

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `in` | `exec` | — |
| `chat` | `string` | `""` |
| `typing` | `boolean` | `true` |

## Pins de salida

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `then` | `exec` | — |
