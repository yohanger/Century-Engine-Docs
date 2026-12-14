---
title: "Get / Set activeIndex"
sidebar_position: 144
---

El consumidor Widget genera estas operaciones como pareja. Target es una referencia viva de control, no un nombre de control ni un identificador serializado.

| Operación | Identificador | Clase |
| --- | --- | --- |
| Get | `widget.get:activeIndex:number` | pure |
| Set | `widget.set:activeIndex:number` | effect |


## Firmas

| Operación | Entradas | Salidas |
| --- | --- | --- |
| Get | `target:control:WidgetSwitcher` | `value:number` |
| Set | `in:exec`, `target:control:WidgetSwitcher`, `value:number` | `then:exec` |


## Controles objetivo

[WidgetSwitcher](../widgets/WidgetSwitcher.md).

Un tipo objetivo compatible es necesario, pero no establece que toda instancia o layout permita la escritura.
