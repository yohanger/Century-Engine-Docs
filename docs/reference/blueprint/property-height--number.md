---
title: "Get / Set height"
sidebar_position: 119
---

These operations are generated as a pair by the Widget consumer. The target is a live control reference, not a control name or a serialized identifier.

| Operation | Identifier | Kind |
| --- | --- | --- |
| Get | `widget.get:height:number` | pure |
| Set | `widget.set:height:number` | effect |


## Signatures

| Operation | Inputs | Outputs |
| --- | --- | --- |
| Get | `target:control:CanvasPanel\|HorizontalBox\|VerticalBox\|Overlay\|GridPanel\|UniformGridPanel\|WrapBox\|ScrollBox\|WidgetSwitcher\|SizeBox\|ScaleBox\|NamedSlot\|Border\|Button\|TextBlock\|RichTextBlock\|Image\|CheckBox\|Slider\|VideoSurface\|Waveform\|ProgressBar\|EditableText\|EditableTextBox\|MultilineText\|ComboBox\|Spacer\|InventoryGrid\|ListView\|UserWidget` | `value:number` |
| Set | `in:exec`, `target:control:CanvasPanel\|HorizontalBox\|VerticalBox\|Overlay\|GridPanel\|UniformGridPanel\|WrapBox\|ScrollBox\|WidgetSwitcher\|SizeBox\|ScaleBox\|NamedSlot\|Border\|Button\|TextBlock\|RichTextBlock\|Image\|CheckBox\|Slider\|VideoSurface\|Waveform\|ProgressBar\|EditableText\|EditableTextBox\|MultilineText\|ComboBox\|Spacer\|InventoryGrid\|ListView\|UserWidget`, `value:number` | `then:exec` |


## Target controls

[CanvasPanel](../widgets/CanvasPanel.md), [HorizontalBox](../widgets/HorizontalBox.md), [VerticalBox](../widgets/VerticalBox.md), [Overlay](../widgets/Overlay.md), [GridPanel](../widgets/GridPanel.md), [UniformGridPanel](../widgets/UniformGridPanel.md), [WrapBox](../widgets/WrapBox.md), [ScrollBox](../widgets/ScrollBox.md), [WidgetSwitcher](../widgets/WidgetSwitcher.md), [SizeBox](../widgets/SizeBox.md), [ScaleBox](../widgets/ScaleBox.md), [NamedSlot](../widgets/NamedSlot.md), [Border](../widgets/Border.md), [Button](../widgets/Button.md), [TextBlock](../widgets/TextBlock.md), [RichTextBlock](../widgets/RichTextBlock.md), [Image](../widgets/Image.md), [CheckBox](../widgets/CheckBox.md), [Slider](../widgets/Slider.md), [VideoSurface](../widgets/VideoSurface.md), [Waveform](../widgets/Waveform.md), [ProgressBar](../widgets/ProgressBar.md), [EditableText](../widgets/EditableText.md), [EditableTextBox](../widgets/EditableTextBox.md), [MultilineText](../widgets/MultilineText.md), [ComboBox](../widgets/ComboBox.md), [Spacer](../widgets/Spacer.md), [InventoryGrid](../widgets/InventoryGrid.md), [ListView](../widgets/ListView.md), [UserWidget](../widgets/UserWidget.md).

The layout owner still determines which dimensions are editable. A fixed Canvas dimension is owned by its slot; the control property is not always the final measured size.

A compatible target type is necessary but does not establish that every particular instance or layout permits the write.
