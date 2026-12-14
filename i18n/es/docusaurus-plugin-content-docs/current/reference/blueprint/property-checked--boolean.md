---
title: "Get / Set checked"
sidebar_position: 162
---

El consumidor Widget genera estas operaciones como pareja. Target es una referencia viva de control, no un nombre de control ni un identificador serializado.

| Operación | Identificador | Clase |
| --- | --- | --- |
| Get | `widget.get:checked:boolean` | pure |
| Set | `widget.set:checked:boolean` | effect |


## Firmas

| Operación | Entradas | Salidas |
| --- | --- | --- |
| Get | `target:control:CheckBox` | `value:boolean` |
| Set | `in:exec`, `target:control:CheckBox`, `value:boolean` | `then:exec` |


## Controles objetivo

[CheckBox](../widgets/CheckBox.md).

Un tipo objetivo compatible es necesario, pero no establece que toda instancia o layout permita la escritura.
