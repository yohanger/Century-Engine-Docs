---
title: "Switch"
sidebar_position: 4
---

Dirige la ejecución a Match o Default según el caso.

| Campo | Valor |
| --- | --- |
| Identificador | `flow.switch` |
| Categoría | Flow |
| Clase | `switch` |

## Pins de entrada

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `in` | `exec` | — |
| `value` | `string` | `""` |
| `case` | `string` | `""` |

## Pins de salida

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `match` | `exec` | — |
| `default` | `exec` | — |
