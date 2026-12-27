---
title: "Get / Set autoplay"
sidebar_position: 249
---

El consumidor Widget genera estas operaciones como pareja. Target es una referencia viva de control, no un nombre de control ni un identificador serializado.

| Operación | Identificador | Clase |
| --- | --- | --- |
| Get | `widget.get:autoplay:boolean` | pure |
| Set | `widget.set:autoplay:boolean` | effect |


## Firmas

| Operación | Entradas | Salidas |
| --- | --- | --- |
| Get | `target:control:VideoSurface` | `value:boolean` |
| Set | `in:exec`, `target:control:VideoSurface`, `value:boolean` | `then:exec` |


## Controles objetivo

[VideoSurface](../widgets/VideoSurface.md).

Un tipo objetivo compatible es necesario, pero no establece que toda instancia o layout permita la escritura.
