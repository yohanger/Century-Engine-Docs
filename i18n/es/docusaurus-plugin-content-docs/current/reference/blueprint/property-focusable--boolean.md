---
title: "Get / Set focusable"
sidebar_position: 151
---

El consumidor Widget genera estas operaciones como pareja. Target es una referencia viva de control, no un nombre de control ni un identificador serializado.

| Operación | Identificador | Clase |
| --- | --- | --- |
| Get | `widget.get:focusable:boolean` | pure |
| Set | `widget.set:focusable:boolean` | effect |


## Firmas

| Operación | Entradas | Salidas |
| --- | --- | --- |
| Get | `target:control:Button\|CheckBox\|Slider\|EditableText\|EditableTextBox\|MultilineText\|ComboBox\|InventoryGrid\|ListView\|UserWidget` | `value:boolean` |
| Set | `in:exec`, `target:control:Button\|CheckBox\|Slider\|EditableText\|EditableTextBox\|MultilineText\|ComboBox\|InventoryGrid\|ListView\|UserWidget`, `value:boolean` | `then:exec` |


## Controles objetivo

[Button](../widgets/Button.md), [CheckBox](../widgets/CheckBox.md), [Slider](../widgets/Slider.md), [EditableText](../widgets/EditableText.md), [EditableTextBox](../widgets/EditableTextBox.md), [MultilineText](../widgets/MultilineText.md), [ComboBox](../widgets/ComboBox.md), [InventoryGrid](../widgets/InventoryGrid.md), [ListView](../widgets/ListView.md), [UserWidget](../widgets/UserWidget.md).

Un tipo objetivo compatible es necesario, pero no establece que toda instancia o layout permita la escritura.
