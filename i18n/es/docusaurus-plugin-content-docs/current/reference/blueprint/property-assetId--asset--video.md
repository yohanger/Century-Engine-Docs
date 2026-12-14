---
title: "Get / Set assetId"
sidebar_position: 175
---

El consumidor Widget genera estas operaciones como pareja. Target es una referencia viva de control, no un nombre de control ni un identificador serializado.

| Operación | Identificador | Clase |
| --- | --- | --- |
| Get | `widget.get:assetId:asset:video` | pure |
| Set | `widget.set:assetId:asset:video` | effect |


## Firmas

| Operación | Entradas | Salidas |
| --- | --- | --- |
| Get | `target:control:VideoSurface` | `value:asset:video` |
| Set | `in:exec`, `target:control:VideoSurface`, `value:asset:video` | `then:exec` |


## Controles objetivo

[VideoSurface](../widgets/VideoSurface.md).

Un tipo objetivo compatible es necesario, pero no establece que toda instancia o layout permita la escritura.
