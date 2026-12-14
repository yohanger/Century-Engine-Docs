---
title: "OR"
sidebar_position: 45
---

True when any operand is true; supports 2–32 inputs.

| Field | Value |
| --- | --- |
| Identifier | `logic.or` |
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
