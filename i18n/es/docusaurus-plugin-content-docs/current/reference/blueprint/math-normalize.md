---
title: "Normalize Range"
sidebar_position: 32
---

Calcula (value − min) / (max − min). Un intervalo de longitud cero produce error; no aplica clamp.

| Campo | Valor |
| --- | --- |
| Identificador | `math.normalize` |
| Categoría | Math |
| Clase | `pure` |

## Pins de entrada

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `value` | `number` | `0` |
| `min` | `number` | `0` |
| `max` | `number` | `1` |

## Pins de salida

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `result` | `number` | `0` |
