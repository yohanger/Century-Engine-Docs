---
title: "Get / Set options"
sidebar_position: 180
---

El consumidor Widget genera estas operaciones como pareja. Target es una referencia viva de control, no un nombre de control ni un identificador serializado.

| Operación | Identificador | Clase |
| --- | --- | --- |
| Get | `widget.get:options:array` | pure |
| Set | `widget.set:options:array` | effect |


## Firmas

| Operación | Entradas | Salidas |
| --- | --- | --- |
| Get | `target:control:ComboBox` | `value:array` |
| Set | `in:exec`, `target:control:ComboBox`, `value:array` | `then:exec` |


## Controles objetivo

[ComboBox](../widgets/ComboBox.md).

Un tipo objetivo compatible es necesario, pero no establece que toda instancia o layout permita la escritura.
