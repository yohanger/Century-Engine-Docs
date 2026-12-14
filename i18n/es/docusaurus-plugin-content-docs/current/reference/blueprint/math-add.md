---
title: "Add"
sidebar_position: 8
---

Suma los operandos; admite de 2 a 32 entradas.

| Campo | Valor |
| --- | --- |
| Identificador | `math.add` |
| Categoría | Math |
| Clase | `pure` |

## Pins de entrada

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `a` | `number` | `0` |
| `b` | `number` | `0` |

## Pins de salida

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `value` | `number` | `0` |

Configura `operandCount` entre 2 y 32. Las entradas adicionales son `operand3`, `operand4` y sucesivas. Los dos ports originales conservan sus valores iniciales.
