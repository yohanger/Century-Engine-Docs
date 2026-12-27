---
title: "Step Text Reveal"
sidebar_position: 112
---

Advances a text reveal cursor by the elapsed time and speed.

| Field | Value |
| --- | --- |
| Identifier | `text.revealStep` |
| Category | Text |
| Kind | `pure` |

## Input pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `message` | `object` | `{}` |
| `cursor` | `object` | `{}` |
| `delta` | `number` | `0` |
| `speed` | `number` | `48` |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `cursor` | `object` | `{}` |
