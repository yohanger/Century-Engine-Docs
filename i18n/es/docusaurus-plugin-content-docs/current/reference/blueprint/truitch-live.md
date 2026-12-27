---
title: "Start Truitch Stream"
sidebar_position: 171
---

Empieza un directo y reproduce su vídeo.

| Campo | Valor |
| --- | --- |
| Identificador | `truitch.live` |
| Categoría | Truitch |
| Clase | `effect` |

## Pins de entrada

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `in` | `exec` | — |
| `channel` | `string` | `""` |
| `title` | `string` | `""` |
| `titleKey` | `string` | `""` |
| `category` | `string` | `""` |
| `video` | `asset:video` | `""` |
| `image` | `asset:texture` | `""` |
| `avatar` | `asset:texture` | `""` |
| `viewers` | `number` | `0` |
| `followers` | `number` | `0` |
| `loop` | `boolean` | `false` |

## Pins de salida

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `then` | `exec` | — |
