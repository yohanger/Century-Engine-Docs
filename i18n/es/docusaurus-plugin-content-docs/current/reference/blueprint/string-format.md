---
title: "Format Text"
sidebar_position: 51
---

Sustituye marcadores numéricos como `{0}`; índices ausentes conservan el marcador y valores nulos suministrados se vuelven cadenas vacías.

| Campo | Valor |
| --- | --- |
| Identificador | `string.format` |
| Categoría | String |
| Clase | `pure` |

## Pins de entrada

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `format` | `string` | `{0}` |
| `values` | `array` | `[]` |

## Pins de salida

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `value` | `string` | `""` |
