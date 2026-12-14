---
title: "AND"
sidebar_position: 44
---

True when every operand is true; supports 2–32 inputs. Extra operands default to true.

| Field | Value |
| --- | --- |
| Identifier | `logic.and` |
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
