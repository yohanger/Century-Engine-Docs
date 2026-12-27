---
title: "Get / Set thickness"
sidebar_position: 253
---

El consumidor Widget genera estas operaciones como pareja. Target es una referencia viva de control, no un nombre de control ni un identificador serializado.

| Operación | Identificador | Clase |
| --- | --- | --- |
| Get | `widget.get:thickness:number` | pure |
| Set | `widget.set:thickness:number` | effect |


## Firmas

| Operación | Entradas | Salidas |
| --- | --- | --- |
| Get | `target:control:ProgressBar` | `value:number` |
| Set | `in:exec`, `target:control:ProgressBar`, `value:number` | `then:exec` |


## Controles objetivo

[ProgressBar](../widgets/ProgressBar.md).

Un tipo objetivo compatible es necesario, pero no establece que toda instancia o layout permita la escritura.
