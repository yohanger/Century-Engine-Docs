---
title: "Get / Set assetId"
sidebar_position: 159
---

El consumidor Widget genera estas operaciones como pareja. Target es una referencia viva de control, no un nombre de control ni un identificador serializado.

| Operación | Identificador | Clase |
| --- | --- | --- |
| Get | `widget.get:assetId:asset:texture` | pure |
| Set | `widget.set:assetId:asset:texture` | effect |


## Firmas

| Operación | Entradas | Salidas |
| --- | --- | --- |
| Get | `target:control:Image` | `value:asset:texture` |
| Set | `in:exec`, `target:control:Image`, `value:asset:texture` | `then:exec` |


## Controles objetivo

[Image](../widgets/Image.md).

Un tipo objetivo compatible es necesario, pero no establece que toda instancia o layout permita la escritura.
