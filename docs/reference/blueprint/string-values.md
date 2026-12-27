---
title: "Text with Arguments"
sidebar_position: 143
---

Replaces the numbered markers 0, 1 and 2 of the format, written between braces, with the three arguments.

| Field | Value |
| --- | --- |
| Identifier | `string.values` |
| Category | String |
| Kind | `pure` |

## Input pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `format` | `string` | `""` |
| `first` | `json` | `null` |
| `second` | `json` | `null` |
| `third` | `json` | `null` |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `value` | `string` | `""` |
