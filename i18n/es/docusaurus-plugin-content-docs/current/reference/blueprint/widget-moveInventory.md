---
title: "Move Inventory Slot"
sidebar_position: 81
---

Solicita movimiento entre ranuras y devuelve si tuvo éxito.

| Campo | Valor |
| --- | --- |
| Identificador | `widget.moveInventory` |
| Categoría | Widget |
| Clase | `effect` |

## Pins de entrada

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `in` | `exec` | — |
| `target` | `control:InventoryGrid` | — |
| `from` | `number` | `0` |
| `to` | `number` | `0` |

## Pins de salida

| Pin | Tipo | Valor inicial del descriptor |
| --- | --- | --- |
| `then` | `exec` | — |
| `success` | `boolean` | `false` |
