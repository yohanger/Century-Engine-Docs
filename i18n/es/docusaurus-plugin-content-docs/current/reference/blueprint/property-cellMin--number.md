---
title: "Get / Set cellMin"
sidebar_position: 184
---

El consumidor Widget genera estas operaciones como pareja. Target es una referencia viva de control, no un nombre de control ni un identificador serializado.

| Operación | Identificador | Clase |
| --- | --- | --- |
| Get | `widget.get:cellMin:number` | pure |
| Set | `widget.set:cellMin:number` | effect |


## Firmas

| Operación | Entradas | Salidas |
| --- | --- | --- |
| Get | `target:control:InventoryGrid` | `value:number` |
| Set | `in:exec`, `target:control:InventoryGrid`, `value:number` | `then:exec` |


## Controles objetivo

[InventoryGrid](../widgets/InventoryGrid.md).

Un tipo objetivo compatible es necesario, pero no establece que toda instancia o layout permita la escritura.
