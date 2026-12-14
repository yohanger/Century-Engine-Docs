---
title: "Get / Set gap"
sidebar_position: 185
---

El consumidor Widget genera estas operaciones como pareja. Target es una referencia viva de control, no un nombre de control ni un identificador serializado.

| Operación | Identificador | Clase |
| --- | --- | --- |
| Get | `widget.get:gap:number` | pure |
| Set | `widget.set:gap:number` | effect |


## Firmas

| Operación | Entradas | Salidas |
| --- | --- | --- |
| Get | `target:control:InventoryGrid` | `value:number` |
| Set | `in:exec`, `target:control:InventoryGrid`, `value:number` | `then:exec` |


## Controles objetivo

[InventoryGrid](../widgets/InventoryGrid.md).

Un tipo objetivo compatible es necesario, pero no establece que toda instancia o layout permita la escritura.
