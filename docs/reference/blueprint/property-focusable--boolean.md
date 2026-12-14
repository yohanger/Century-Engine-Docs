---
title: "Get / Set focusable"
sidebar_position: 151
---

These operations are generated as a pair by the Widget consumer. The target is a live control reference, not a control name or a serialized identifier.

| Operation | Identifier | Kind |
| --- | --- | --- |
| Get | `widget.get:focusable:boolean` | pure |
| Set | `widget.set:focusable:boolean` | effect |


## Signatures

| Operation | Inputs | Outputs |
| --- | --- | --- |
| Get | `target:control:Button\|CheckBox\|Slider\|EditableText\|EditableTextBox\|MultilineText\|ComboBox\|InventoryGrid\|ListView\|UserWidget` | `value:boolean` |
| Set | `in:exec`, `target:control:Button\|CheckBox\|Slider\|EditableText\|EditableTextBox\|MultilineText\|ComboBox\|InventoryGrid\|ListView\|UserWidget`, `value:boolean` | `then:exec` |


## Target controls

[Button](../widgets/Button.md), [CheckBox](../widgets/CheckBox.md), [Slider](../widgets/Slider.md), [EditableText](../widgets/EditableText.md), [EditableTextBox](../widgets/EditableTextBox.md), [MultilineText](../widgets/MultilineText.md), [ComboBox](../widgets/ComboBox.md), [InventoryGrid](../widgets/InventoryGrid.md), [ListView](../widgets/ListView.md), [UserWidget](../widgets/UserWidget.md).

A compatible target type is necessary but does not establish that every particular instance or layout permits the write.
