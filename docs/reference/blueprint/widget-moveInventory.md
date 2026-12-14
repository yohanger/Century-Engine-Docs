---
title: "Move Inventory Slot"
sidebar_position: 81
---

Requests a move between inventory slots and returns whether it succeeded.

| Field | Value |
| --- | --- |
| Identifier | `widget.moveInventory` |
| Category | Widget |
| Kind | `effect` |

## Input pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `in` | `exec` | — |
| `target` | `control:InventoryGrid` | — |
| `from` | `number` | `0` |
| `to` | `number` | `0` |

## Output pins

| Pin | Type | Descriptor default |
| --- | --- | --- |
| `then` | `exec` | — |
| `success` | `boolean` | `false` |
