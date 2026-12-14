---
title: "Get / Set tabIndex"
sidebar_position: 152
---

El consumidor Widget genera estas operaciones como pareja. Target es una referencia viva de control, no un nombre de control ni un identificador serializado.

| Operación | Identificador | Clase |
| --- | --- | --- |
| Get | `widget.get:tabIndex:number` | pure |
| Set | `widget.set:tabIndex:number` | effect |


## Firmas

| Operación | Entradas | Salidas |
| --- | --- | --- |
| Get | `target:control:Button\|CheckBox\|Slider\|EditableText\|EditableTextBox\|MultilineText\|ComboBox\|InventoryGrid\|ListView\|UserWidget` | `value:number` |
| Set | `in:exec`, `target:control:Button\|CheckBox\|Slider\|EditableText\|EditableTextBox\|MultilineText\|ComboBox\|InventoryGrid\|ListView\|UserWidget`, `value:number` | `then:exec` |


## Controles objetivo

[Button](../widgets/Button.md), [CheckBox](../widgets/CheckBox.md), [Slider](../widgets/Slider.md), [EditableText](../widgets/EditableText.md), [EditableTextBox](../widgets/EditableTextBox.md), [MultilineText](../widgets/MultilineText.md), [ComboBox](../widgets/ComboBox.md), [InventoryGrid](../widgets/InventoryGrid.md), [ListView](../widgets/ListView.md), [UserWidget](../widgets/UserWidget.md).

Un tipo objetivo compatible es necesario, pero no establece que toda instancia o layout permita la escritura.
