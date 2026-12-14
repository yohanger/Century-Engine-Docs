---
title: "Play Animation"
sidebar_position: 90
---

Reproduce una animación en su instancia Widget propietaria. Se rechaza una animación de otra instancia.

| Campo | Valor |
| --- | --- |
| Identificador | `animation.target.play` |
| Categoría | Animation |
| Clase | `effect` |

## Pins de entrada

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `in` | `exec` | — |
| `target` | `instance` | — |
| `animation` | `animation` | — |
| `loops` | `number` | `1` |
| `speed` | `number` | `1` |
| `reverse` | `boolean` | `false` |

## Pins de salida

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `then` | `exec` | — |
