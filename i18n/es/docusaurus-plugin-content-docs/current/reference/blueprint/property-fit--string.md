---
title: "Get / Set fit"
sidebar_position: 160
---

El consumidor Widget genera estas operaciones como pareja. Target es una referencia viva de control, no un nombre de control ni un identificador serializado.

| Operación | Identificador | Clase |
| --- | --- | --- |
| Get | `widget.get:fit:string` | pure |
| Set | `widget.set:fit:string` | effect |


## Firmas

| Operación | Entradas | Salidas |
| --- | --- | --- |
| Get | `target:control:Image\|VideoSurface` | `value:string` |
| Set | `in:exec`, `target:control:Image\|VideoSurface`, `value:string` | `then:exec` |


## Controles objetivo

[Image](../widgets/Image.md), [VideoSurface](../widgets/VideoSurface.md).

Un tipo objetivo compatible es necesario, pero no establece que toda instancia o layout permita la escritura.
