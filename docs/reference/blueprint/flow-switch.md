---
title: "Switch"
sidebar_position: 4
---

Routes execution to Match or Default according to the case.

| Field | Value |
| --- | --- |
| Identifier | `flow.switch` |
| Category | Flow |
| Kind | `switch` |

## Input pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `in` | `exec` | — |
| `value` | `string` | `""` |
| `case` | `string` | `""` |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `match` | `exec` | — |
| `default` | `exec` | — |
