---
title: "Get / Set waveColumns"
sidebar_position: 178
---

El consumidor Widget genera estas operaciones como pareja. Target es una referencia viva de control, no un nombre de control ni un identificador serializado.

| Operación | Identificador | Clase |
| --- | --- | --- |
| Get | `widget.get:waveColumns:number` | pure |
| Set | `widget.set:waveColumns:number` | effect |


## Firmas

| Operación | Entradas | Salidas |
| --- | --- | --- |
| Get | `target:control:Waveform` | `value:number` |
| Set | `in:exec`, `target:control:Waveform`, `value:number` | `then:exec` |


## Controles objetivo

[Waveform](../widgets/Waveform.md).

Un tipo objetivo compatible es necesario, pero no establece que toda instancia o layout permita la escritura.
