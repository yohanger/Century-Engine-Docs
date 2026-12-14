---
title: "AND"
sidebar_position: 44
---

Verdadero cuando todos los operandos son verdaderos; admite de 2 a 32. Los adicionales inician en true.

| Campo | Valor |
| --- | --- |
| Identificador | `logic.and` |
| Categoría | Logic |
| Clase | `pure` |

## Pins de entrada

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `a` | `boolean` | `false` |
| `b` | `boolean` | `false` |

## Pins de salida

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `value` | `boolean` | `false` |

Configura `operandCount` entre 2 y 32. Las entradas adicionales son `operand3`, `operand4` y sucesivas. Los dos ports originales conservan sus valores iniciales.
