---
title: "Get / Set selectable"
sidebar_position: 189
---

El consumidor Widget genera estas operaciones como pareja. Target es una referencia viva de control, no un nombre de control ni un identificador serializado.

| Operación | Identificador | Clase |
| --- | --- | --- |
| Get | `widget.get:selectable:boolean` | pure |
| Set | `widget.set:selectable:boolean` | effect |


## Firmas

| Operación | Entradas | Salidas |
| --- | --- | --- |
| Get | `target:control:ListView` | `value:boolean` |
| Set | `in:exec`, `target:control:ListView`, `value:boolean` | `then:exec` |


## Controles objetivo

[ListView](../widgets/ListView.md).

Un tipo objetivo compatible es necesario, pero no establece que toda instancia o layout permita la escritura.
