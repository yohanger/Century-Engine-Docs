---
title: "Get / Set min"
sidebar_position: 163
---

El consumidor Widget genera estas operaciones como pareja. Target es una referencia viva de control, no un nombre de control ni un identificador serializado.

| Operación | Identificador | Clase |
| --- | --- | --- |
| Get | `widget.get:min:number` | pure |
| Set | `widget.set:min:number` | effect |


## Firmas

| Operación | Entradas | Salidas |
| --- | --- | --- |
| Get | `target:control:Slider` | `value:number` |
| Set | `in:exec`, `target:control:Slider`, `value:number` | `then:exec` |


## Controles objetivo

[Slider](../widgets/Slider.md).

Un tipo objetivo compatible es necesario, pero no establece que toda instancia o layout permita la escritura.
