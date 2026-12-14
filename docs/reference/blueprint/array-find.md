---
title: "Find Item"
sidebar_position: 60
---

Finds the first matching JSON.stringify representation; returns -1 if absent.

| Field | Value |
| --- | --- |
| Identifier | `array.find` |
| Category | Collections |
| Kind | `pure` |

## Input pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `items` | `array` | `[]` |
| `value` | `json` | `null` |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `index` | `number` | `0` |
