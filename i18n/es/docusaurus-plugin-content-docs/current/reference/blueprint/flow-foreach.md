---
title: "For Each"
sidebar_position: 5
---

Proporciona cuerpo de bucle con elemento e índice y salida de finalización.

| Campo | Valor |
| --- | --- |
| Identificador | `flow.foreach` |
| Categoría | Flow |
| Clase | `foreach` |

## Pins de entrada

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `in` | `exec` | — |
| `items` | `array` | `[]` |

## Pins de salida

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `body` | `exec` | — |
| `completed` | `exec` | — |
| `item` | `json` | `null` |
| `index` | `number` | `0` |
