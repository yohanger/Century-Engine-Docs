---
title: "Get / Set selectedIndex"
sidebar_position: 190
---

El consumidor Widget genera estas operaciones como pareja. Target es una referencia viva de control, no un nombre de control ni un identificador serializado.

| Operación | Identificador | Clase |
| --- | --- | --- |
| Get | `widget.get:selectedIndex:number` | pure |
| Set | `widget.set:selectedIndex:number` | effect |


## Firmas

| Operación | Entradas | Salidas |
| --- | --- | --- |
| Get | `target:control:ListView` | `value:number` |
| Set | `in:exec`, `target:control:ListView`, `value:number` | `then:exec` |


## Controles objetivo

[ListView](../widgets/ListView.md).

Un tipo objetivo compatible es necesario, pero no establece que toda instancia o layout permita la escritura.
