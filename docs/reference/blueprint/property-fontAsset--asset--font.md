---
title: "Get / Set fontAsset"
sidebar_position: 147
---

These operations are generated as a pair by the Widget consumer. The target is a live control reference, not a control name or a serialized identifier.

| Operation | Identifier | Kind |
| --- | --- | --- |
| Get | `widget.get:fontAsset:asset:font` | pure |
| Set | `widget.set:fontAsset:asset:font` | effect |


## Signatures

| Operation | Inputs | Outputs |
| --- | --- | --- |
| Get | `target:control:Button\|TextBlock\|RichTextBlock\|CheckBox\|EditableText\|EditableTextBox\|MultilineText\|ComboBox\|InventoryGrid\|ListView` | `value:asset:font` |
| Set | `in:exec`, `target:control:Button\|TextBlock\|RichTextBlock\|CheckBox\|EditableText\|EditableTextBox\|MultilineText\|ComboBox\|InventoryGrid\|ListView`, `value:asset:font` | `then:exec` |


## Target controls

[Button](../widgets/Button.md), [TextBlock](../widgets/TextBlock.md), [RichTextBlock](../widgets/RichTextBlock.md), [CheckBox](../widgets/CheckBox.md), [EditableText](../widgets/EditableText.md), [EditableTextBox](../widgets/EditableTextBox.md), [MultilineText](../widgets/MultilineText.md), [ComboBox](../widgets/ComboBox.md), [InventoryGrid](../widgets/InventoryGrid.md), [ListView](../widgets/ListView.md).

A compatible target type is necessary but does not establish that every particular instance or layout permits the write.
