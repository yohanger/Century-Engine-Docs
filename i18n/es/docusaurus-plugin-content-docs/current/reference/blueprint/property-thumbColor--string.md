---
title: "Get / Set thumbColor"
sidebar_position: 169
---

El consumidor Widget genera estas operaciones como pareja. Target es una referencia viva de control, no un nombre de control ni un identificador serializado.

| Operación | Identificador | Clase |
| --- | --- | --- |
| Get | `widget.get:thumbColor:string` | pure |
| Set | `widget.set:thumbColor:string` | effect |


## Firmas

| Operación | Entradas | Salidas |
| --- | --- | --- |
| Get | `target:control:Slider` | `value:string` |
| Set | `in:exec`, `target:control:Slider`, `value:string` | `then:exec` |


## Controles objetivo

[Slider](../widgets/Slider.md).

Un tipo objetivo compatible es necesario, pero no establece que toda instancia o layout permita la escritura.
