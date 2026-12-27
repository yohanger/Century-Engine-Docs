---
title: "Emit Widget Intent"
sidebar_position: 139
---

Envía desde el Widget una intención con nombre y datos a su propietario.

| Campo | Valor |
| --- | --- |
| Identificador | `widget.intent` |
| Categoría | Widget |
| Clase | `effect` |

## Pins de entrada

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `in` | `exec` | — |
| `name` | `string` | `""` |
| `value` | `json` | `null` |

## Pins de salida

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `then` | `exec` | — |
