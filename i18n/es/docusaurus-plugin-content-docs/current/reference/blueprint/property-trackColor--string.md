---
title: "Get / Set trackColor"
sidebar_position: 167
---

El consumidor Widget genera estas operaciones como pareja. Target es una referencia viva de control, no un nombre de control ni un identificador serializado.

| Operación | Identificador | Clase |
| --- | --- | --- |
| Get | `widget.get:trackColor:string` | pure |
| Set | `widget.set:trackColor:string` | effect |


## Firmas

| Operación | Entradas | Salidas |
| --- | --- | --- |
| Get | `target:control:Slider\|ProgressBar` | `value:string` |
| Set | `in:exec`, `target:control:Slider\|ProgressBar`, `value:string` | `then:exec` |


## Controles objetivo

[Slider](../widgets/Slider.md), [ProgressBar](../widgets/ProgressBar.md).

Un tipo objetivo compatible es necesario, pero no establece que toda instancia o layout permita la escritura.
