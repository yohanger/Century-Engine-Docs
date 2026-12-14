---
title: "Get / Set alt"
sidebar_position: 161
---

El consumidor Widget genera estas operaciones como pareja. Target es una referencia viva de control, no un nombre de control ni un identificador serializado.

| Operación | Identificador | Clase |
| --- | --- | --- |
| Get | `widget.get:alt:string` | pure |
| Set | `widget.set:alt:string` | effect |


## Firmas

| Operación | Entradas | Salidas |
| --- | --- | --- |
| Get | `target:control:Image` | `value:string` |
| Set | `in:exec`, `target:control:Image`, `value:string` | `then:exec` |


## Controles objetivo

[Image](../widgets/Image.md).

Un tipo objetivo compatible es necesario, pero no establece que toda instancia o layout permita la escritura.
