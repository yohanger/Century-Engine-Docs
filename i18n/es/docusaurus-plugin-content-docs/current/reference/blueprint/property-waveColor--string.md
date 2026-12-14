---
title: "Get / Set waveColor"
sidebar_position: 177
---

El consumidor Widget genera estas operaciones como pareja. Target es una referencia viva de control, no un nombre de control ni un identificador serializado.

| Operación | Identificador | Clase |
| --- | --- | --- |
| Get | `widget.get:waveColor:string` | pure |
| Set | `widget.set:waveColor:string` | effect |


## Firmas

| Operación | Entradas | Salidas |
| --- | --- | --- |
| Get | `target:control:Waveform` | `value:string` |
| Set | `in:exec`, `target:control:Waveform`, `value:string` | `then:exec` |


## Controles objetivo

[Waveform](../widgets/Waveform.md).

Un tipo objetivo compatible es necesario, pero no establece que toda instancia o layout permita la escritura.
