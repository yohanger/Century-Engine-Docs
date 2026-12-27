---
title: "Read Text Cursor"
sidebar_position: 113
---

Lee si la aparición terminó, si espera al jugador y el tiempo transcurrido.

| Campo | Valor |
| --- | --- |
| Identificador | `text.revealStatus` |
| Categoría | Text |
| Clase | `pure` |

## Pins de entrada

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `message` | `object` | `{}` |
| `cursor` | `object` | `{}` |

## Pins de salida

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `complete` | `boolean` | `false` |
| `waiting` | `boolean` | `false` |
| `elapsed` | `number` | `0` |
