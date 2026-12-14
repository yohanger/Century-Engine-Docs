---
title: "Get / Set selectedSlot"
sidebar_position: 186
---

El consumidor Widget genera estas operaciones como pareja. Target es una referencia viva de control, no un nombre de control ni un identificador serializado.

| Operación | Identificador | Clase |
| --- | --- | --- |
| Get | `widget.get:selectedSlot:number` | pure |
| Set | `widget.set:selectedSlot:number` | effect |


## Firmas

| Operación | Entradas | Salidas |
| --- | --- | --- |
| Get | `target:control:InventoryGrid` | `value:number` |
| Set | `in:exec`, `target:control:InventoryGrid`, `value:number` | `then:exec` |


## Controles objetivo

[InventoryGrid](../widgets/InventoryGrid.md).

Un tipo objetivo compatible es necesario, pero no establece que toda instancia o layout permita la escritura.
