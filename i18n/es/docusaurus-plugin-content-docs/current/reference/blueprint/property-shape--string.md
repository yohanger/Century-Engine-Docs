---
title: "Get / Set shape"
sidebar_position: 252
---

El consumidor Widget genera estas operaciones como pareja. Target es una referencia viva de control, no un nombre de control ni un identificador serializado.

| Operación | Identificador | Clase |
| --- | --- | --- |
| Get | `widget.get:shape:string` | pure |
| Set | `widget.set:shape:string` | effect |


## Firmas

| Operación | Entradas | Salidas |
| --- | --- | --- |
| Get | `target:control:ProgressBar` | `value:string` |
| Set | `in:exec`, `target:control:ProgressBar`, `value:string` | `then:exec` |


## Controles objetivo

[ProgressBar](../widgets/ProgressBar.md).

Un tipo objetivo compatible es necesario, pero no establece que toda instancia o layout permita la escritura.
