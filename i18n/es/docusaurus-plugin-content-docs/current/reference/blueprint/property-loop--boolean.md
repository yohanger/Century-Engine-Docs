---
title: "Get / Set loop"
sidebar_position: 172
---

El consumidor Widget genera estas operaciones como pareja. Target es una referencia viva de control, no un nombre de control ni un identificador serializado.

| Operación | Identificador | Clase |
| --- | --- | --- |
| Get | `widget.get:loop:boolean` | pure |
| Set | `widget.set:loop:boolean` | effect |


## Firmas

| Operación | Entradas | Salidas |
| --- | --- | --- |
| Get | `target:control:AudioSource\|VideoSurface` | `value:boolean` |
| Set | `in:exec`, `target:control:AudioSource\|VideoSurface`, `value:boolean` | `then:exec` |


## Controles objetivo

[AudioSource](../widgets/AudioSource.md), [VideoSurface](../widgets/VideoSurface.md).

Un tipo objetivo compatible es necesario, pero no establece que toda instancia o layout permita la escritura.
