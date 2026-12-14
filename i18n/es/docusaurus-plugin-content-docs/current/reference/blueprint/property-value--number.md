---
title: "Get / Set value"
sidebar_position: 165
---

El consumidor Widget genera estas operaciones como pareja. Target es una referencia viva de control, no un nombre de control ni un identificador serializado.

| Operación | Identificador | Clase |
| --- | --- | --- |
| Get | `widget.get:value:number` | pure |
| Set | `widget.set:value:number` | effect |


## Firmas

| Operación | Entradas | Salidas |
| --- | --- | --- |
| Get | `target:control:Slider\|ProgressBar` | `value:number` |
| Set | `in:exec`, `target:control:Slider\|ProgressBar`, `value:number` | `then:exec` |


## Controles objetivo

[Slider](../widgets/Slider.md), [ProgressBar](../widgets/ProgressBar.md).

Un tipo objetivo compatible es necesario, pero no establece que toda instancia o layout permita la escritura.
