---
title: "Play Media"
sidebar_position: 85
---

Solicita reproducción y devuelve estado; la operación puede esperar una promesa.

| Campo | Valor |
| --- | --- |
| Identificador | `media.play` |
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
