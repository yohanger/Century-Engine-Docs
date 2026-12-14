---
title: "Get / Set followDialog"
sidebar_position: 158
---

El consumidor Widget genera estas operaciones como pareja. Target es una referencia viva de control, no un nombre de control ni un identificador serializado.

| Operación | Identificador | Clase |
| --- | --- | --- |
| Get | `widget.get:followDialog:boolean` | pure |
| Set | `widget.set:followDialog:boolean` | effect |


## Firmas

| Operación | Entradas | Salidas |
| --- | --- | --- |
| Get | `target:control:RichTextBlock` | `value:boolean` |
| Set | `in:exec`, `target:control:RichTextBlock`, `value:boolean` | `then:exec` |


## Controles objetivo

[RichTextBlock](../widgets/RichTextBlock.md).

Un tipo objetivo compatible es necesario, pero no establece que toda instancia o layout permita la escritura.
