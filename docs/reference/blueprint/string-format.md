---
title: "Format Text"
sidebar_position: 51
---

Replaces numeric placeholders such as `{0}`; missing indices preserve the placeholder and nullish supplied values become empty strings.

| Field | Value |
| --- | --- |
| Identifier | `string.format` |
| Category | String |
| Kind | `pure` |

## Input pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `format` | `string` | `{0}` |
| `values` | `array` | `[]` |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `value` | `string` | `""` |
