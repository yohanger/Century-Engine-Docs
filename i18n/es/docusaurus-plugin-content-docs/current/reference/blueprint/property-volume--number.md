---
title: "Get / Set volume"
sidebar_position: 171
---

El consumidor Widget genera estas operaciones como pareja. Target es una referencia viva de control, no un nombre de control ni un identificador serializado.

| Operación | Identificador | Clase |
| --- | --- | --- |
| Get | `widget.get:volume:number` | pure |
| Set | `widget.set:volume:number` | effect |


## Firmas

| Operación | Entradas | Salidas |
| --- | --- | --- |
| Get | `target:control:AudioSource\|VideoSurface` | `value:number` |
| Set | `in:exec`, `target:control:AudioSource\|VideoSurface`, `value:number` | `then:exec` |


## Controles objetivo

[AudioSource](../widgets/AudioSource.md), [VideoSurface](../widgets/VideoSurface.md).

Un tipo objetivo compatible es necesario, pero no establece que toda instancia o layout permita la escritura.
