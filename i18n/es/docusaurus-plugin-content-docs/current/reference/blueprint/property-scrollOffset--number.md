---
title: "Get / Set scrollOffset"
sidebar_position: 143
---

El consumidor Widget genera estas operaciones como pareja. Target es una referencia viva de control, no un nombre de control ni un identificador serializado.

| Operación | Identificador | Clase |
| --- | --- | --- |
| Get | `widget.get:scrollOffset:number` | pure |
| Set | `widget.set:scrollOffset:number` | effect |


## Firmas

| Operación | Entradas | Salidas |
| --- | --- | --- |
| Get | `target:control:ScrollBox\|InventoryGrid\|ListView` | `value:number` |
| Set | `in:exec`, `target:control:ScrollBox\|InventoryGrid\|ListView`, `value:number` | `then:exec` |


## Controles objetivo

[ScrollBox](../widgets/ScrollBox.md), [InventoryGrid](../widgets/InventoryGrid.md), [ListView](../widgets/ListView.md).

Un tipo objetivo compatible es necesario, pero no establece que toda instancia o layout permita la escritura.
