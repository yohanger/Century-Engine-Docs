---
title: "XOR"
sidebar_position: 46
---

Computes exclusive OR, reducing 2–32 Boolean operands in order.

| Field | Value |
| --- | --- |
| Identifier | `logic.xor` |
| Category | Logic |
| Kind | `pure` |

## Input pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `a` | `boolean` | `false` |
| `b` | `boolean` | `false` |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `value` | `boolean` | `false` |

Configure `operandCount` between 2 and 32. Further inputs are `operand3`, `operand4` and so on. The original two ports keep their original defaults.
