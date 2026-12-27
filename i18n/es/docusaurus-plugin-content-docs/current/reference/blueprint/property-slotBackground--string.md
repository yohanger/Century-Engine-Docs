---
title: "Get / Set slotBackground"
sidebar_position: 264
---

El consumidor Widget genera estas operaciones como pareja. Target es una referencia viva de control, no un nombre de control ni un identificador serializado.

| Operación | Identificador | Clase |
| --- | --- | --- |
| Get | `widget.get:slotBackground:string` | pure |
| Set | `widget.set:slotBackground:string` | effect |


## Firmas

| Operación | Entradas | Salidas |
| --- | --- | --- |
| Get | `target:control:InventoryGrid` | `value:string` |
| Set | `in:exec`, `target:control:InventoryGrid`, `value:string` | `then:exec` |


## Controles objetivo

[InventoryGrid](../widgets/InventoryGrid.md).

Un tipo objetivo compatible es necesario, pero no establece que toda instancia o layout permita la escritura.
