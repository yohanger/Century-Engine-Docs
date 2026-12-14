---
title: "Prepare Media"
sidebar_position: 89
---

Solicita preparar una fuente multimedia; devuelve el estado resultante.

| Campo | Valor |
| --- | --- |
| Identificador | `media.prepare` |
| Categoría | Multimedia |
| Clase | `latent` |

## Pins de entrada

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `in` | `exec` | — |
| `target` | `control:AudioSource\|VideoSurface` | — |

## Pins de salida

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `then` | `exec` | — |
| `state` | `object` | `{}` |
