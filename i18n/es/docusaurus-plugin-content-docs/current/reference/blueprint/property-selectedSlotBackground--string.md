---
title: "Get / Set selectedSlotBackground"
sidebar_position: 266
---

El consumidor Widget genera estas operaciones como pareja. Target es una referencia viva de control, no un nombre de control ni un identificador serializado.

| Operación | Identificador | Clase |
| --- | --- | --- |
| Get | `widget.get:selectedSlotBackground:string` | pure |
| Set | `widget.set:selectedSlotBackground:string` | effect |


## Firmas

| Operación | Entradas | Salidas |
| --- | --- | --- |
| Get | `target:control:InventoryGrid` | `value:string` |
| Set | `in:exec`, `target:control:InventoryGrid`, `value:string` | `then:exec` |


## Controles objetivo

[InventoryGrid](../widgets/InventoryGrid.md).

Un tipo objetivo compatible es necesario, pero no establece que toda instancia o layout permita la escritura.
