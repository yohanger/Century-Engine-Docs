---
title: "Get Field"
sidebar_position: 62
---

Devuelve copia de campo propio o null si no existe. Se rechazan __proto__, constructor y prototype.

| Campo | Valor |
| --- | --- |
| Identificador | `object.get` |
| Categoría | Structures |
| Clase | `pure` |

## Pins de entrada

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `object` | `object` | `{}` |
| `key` | `string` | `""` |

## Pins de salida

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `value` | `json` | `null` |
