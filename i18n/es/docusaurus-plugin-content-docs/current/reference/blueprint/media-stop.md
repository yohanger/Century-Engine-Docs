---
title: "Stop Media"
sidebar_position: 87
---

Solicita detener la fuente multimedia seleccionada y devuelve estado.

| Campo | Valor |
| --- | --- |
| Identificador | `media.stop` |
| Categoría | Multimedia |
| Clase | `effect` |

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
