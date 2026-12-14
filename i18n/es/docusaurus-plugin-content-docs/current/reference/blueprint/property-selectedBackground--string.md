---
title: "Get / Set selectedBackground"
sidebar_position: 192
---

El consumidor Widget genera estas operaciones como pareja. Target es una referencia viva de control, no un nombre de control ni un identificador serializado.

| Operación | Identificador | Clase |
| --- | --- | --- |
| Get | `widget.get:selectedBackground:string` | pure |
| Set | `widget.set:selectedBackground:string` | effect |


## Firmas

| Operación | Entradas | Salidas |
| --- | --- | --- |
| Get | `target:control:ListView` | `value:string` |
| Set | `in:exec`, `target:control:ListView`, `value:string` | `then:exec` |


## Controles objetivo

[ListView](../widgets/ListView.md).

Un tipo objetivo compatible es necesario, pero no establece que toda instancia o layout permita la escritura.
