---
title: "Get / Set placeholder"
sidebar_position: 179
---

El consumidor Widget genera estas operaciones como pareja. Target es una referencia viva de control, no un nombre de control ni un identificador serializado.

| Operación | Identificador | Clase |
| --- | --- | --- |
| Get | `widget.get:placeholder:string` | pure |
| Set | `widget.set:placeholder:string` | effect |


## Firmas

| Operación | Entradas | Salidas |
| --- | --- | --- |
| Get | `target:control:EditableText\|EditableTextBox\|MultilineText` | `value:string` |
| Set | `in:exec`, `target:control:EditableText\|EditableTextBox\|MultilineText`, `value:string` | `then:exec` |


## Controles objetivo

[EditableText](../widgets/EditableText.md), [EditableTextBox](../widgets/EditableTextBox.md), [MultilineText](../widgets/MultilineText.md).

Un tipo objetivo compatible es necesario, pero no establece que toda instancia o layout permita la escritura.
