---
title: "Get / Set assetId"
sidebar_position: 170
---

El consumidor Widget genera estas operaciones como pareja. Target es una referencia viva de control, no un nombre de control ni un identificador serializado.

| Operación | Identificador | Clase |
| --- | --- | --- |
| Get | `widget.get:assetId:asset:audio` | pure |
| Set | `widget.set:assetId:asset:audio` | effect |


## Firmas

| Operación | Entradas | Salidas |
| --- | --- | --- |
| Get | `target:control:AudioSource` | `value:asset:audio` |
| Set | `in:exec`, `target:control:AudioSource`, `value:asset:audio` | `then:exec` |


## Controles objetivo

[AudioSource](../widgets/AudioSource.md).

Un tipo objetivo compatible es necesario, pero no establece que toda instancia o layout permita la escritura.
