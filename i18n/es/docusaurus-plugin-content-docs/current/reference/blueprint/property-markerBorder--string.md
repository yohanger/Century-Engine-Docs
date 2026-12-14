---
title: "Get / Set markerBorder"
sidebar_position: 193
---

El consumidor Widget genera estas operaciones como pareja. Target es una referencia viva de control, no un nombre de control ni un identificador serializado.

| Operación | Identificador | Clase |
| --- | --- | --- |
| Get | `widget.get:markerBorder:string` | pure |
| Set | `widget.set:markerBorder:string` | effect |


## Firmas

| Operación | Entradas | Salidas |
| --- | --- | --- |
| Get | `target:control:ListView` | `value:string` |
| Set | `in:exec`, `target:control:ListView`, `value:string` | `then:exec` |


## Controles objetivo

[ListView](../widgets/ListView.md).

Un tipo objetivo compatible es necesario, pero no establece que toda instancia o layout permita la escritura.
