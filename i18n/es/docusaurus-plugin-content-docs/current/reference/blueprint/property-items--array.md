---
title: "Get / Set items"
sidebar_position: 182
---

El consumidor Widget genera estas operaciones como pareja. Target es una referencia viva de control, no un nombre de control ni un identificador serializado.

| Operación | Identificador | Clase |
| --- | --- | --- |
| Get | `widget.get:items:array` | pure |
| Set | `widget.set:items:array` | effect |


## Firmas

| Operación | Entradas | Salidas |
| --- | --- | --- |
| Get | `target:control:InventoryGrid\|ListView` | `value:array` |
| Set | `in:exec`, `target:control:InventoryGrid\|ListView`, `value:array` | `then:exec` |


## Controles objetivo

[InventoryGrid](../widgets/InventoryGrid.md), [ListView](../widgets/ListView.md).

Un tipo objetivo compatible es necesario, pero no establece que toda instancia o layout permita la escritura.
