---
title: "Get / Set value"
sidebar_position: 181
---

El consumidor Widget genera estas operaciones como pareja. Target es una referencia viva de control, no un nombre de control ni un identificador serializado.

| Operación | Identificador | Clase |
| --- | --- | --- |
| Get | `widget.get:value:string` | pure |
| Set | `widget.set:value:string` | effect |


## Firmas

| Operación | Entradas | Salidas |
| --- | --- | --- |
| Get | `target:control:ComboBox` | `value:string` |
| Set | `in:exec`, `target:control:ComboBox`, `value:string` | `then:exec` |


## Controles objetivo

[ComboBox](../widgets/ComboBox.md).

Un tipo objetivo compatible es necesario, pero no establece que toda instancia o layout permita la escritura.
