---
title: "Get / Set fontAsset"
sidebar_position: 147
---

El consumidor Widget genera estas operaciones como pareja. Target es una referencia viva de control, no un nombre de control ni un identificador serializado.

| Operación | Identificador | Clase |
| --- | --- | --- |
| Get | `widget.get:fontAsset:asset:font` | pure |
| Set | `widget.set:fontAsset:asset:font` | effect |


## Firmas

| Operación | Entradas | Salidas |
| --- | --- | --- |
| Get | `target:control:Button\|TextBlock\|RichTextBlock\|CheckBox\|EditableText\|EditableTextBox\|MultilineText\|ComboBox\|InventoryGrid\|ListView` | `value:asset:font` |
| Set | `in:exec`, `target:control:Button\|TextBlock\|RichTextBlock\|CheckBox\|EditableText\|EditableTextBox\|MultilineText\|ComboBox\|InventoryGrid\|ListView`, `value:asset:font` | `then:exec` |


## Controles objetivo

[Button](../widgets/Button.md), [TextBlock](../widgets/TextBlock.md), [RichTextBlock](../widgets/RichTextBlock.md), [CheckBox](../widgets/CheckBox.md), [EditableText](../widgets/EditableText.md), [EditableTextBox](../widgets/EditableTextBox.md), [MultilineText](../widgets/MultilineText.md), [ComboBox](../widgets/ComboBox.md), [InventoryGrid](../widgets/InventoryGrid.md), [ListView](../widgets/ListView.md).

Un tipo objetivo compatible es necesario, pero no establece que toda instancia o layout permita la escritura.
