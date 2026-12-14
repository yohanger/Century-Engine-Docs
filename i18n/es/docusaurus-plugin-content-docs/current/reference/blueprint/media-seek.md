---
title: "Seek Media"
sidebar_position: 88
---

Solicita posicionar multimedia en los segundos indicados y devuelve estado.

| Campo | Valor |
| --- | --- |
| Identificador | `media.seek` |
| Categoría | Multimedia |
| Clase | `latent` |

## Pins de entrada

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `in` | `exec` | — |
| `target` | `control:AudioSource\|VideoSurface` | — |
| `seconds` | `number` | `0` |

## Pins de salida

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `then` | `exec` | — |
| `state` | `object` | `{}` |
