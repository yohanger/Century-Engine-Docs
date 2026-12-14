---
title: "Multiply"
sidebar_position: 10
---

Multiplies the operands; supports 2–32 inputs. Additional operands default to one.

| Field | Value |
| --- | --- |
| Identifier | `math.multiply` |
| Category | Math |
| Kind | `pure` |

## Input pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `a` | `number` | `0` |
| `b` | `number` | `0` |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `value` | `number` | `0` |

Configure `operandCount` between 2 and 32. Further inputs are `operand3`, `operand4` and so on. The original two ports keep their original defaults.
