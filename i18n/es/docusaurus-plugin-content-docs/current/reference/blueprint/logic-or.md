---
title: "OR"
sidebar_position: 45
---

Verdadero cuando algún operando es verdadero; admite de 2 a 32.

| Campo | Valor |
| --- | --- |
| Identificador | `logic.or` |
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
