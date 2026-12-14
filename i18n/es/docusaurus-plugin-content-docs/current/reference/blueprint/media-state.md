---
title: "Get Media State"
sidebar_position: 95
---

Devuelve el objeto de estado multimedia del host.

| Campo | Valor |
| --- | --- |
| Identificador | `media.state` |
| Categoría | Multimedia |
| Clase | `pure` |

## Pins de entrada

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `target` | `control:AudioSource\|VideoSurface` | — |

## Pins de salida

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `state` | `object` | `{}` |
