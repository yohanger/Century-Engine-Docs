---
title: "Get / Set enabled"
sidebar_position: 113
---

El consumidor Widget genera estas operaciones como pareja. Target es una referencia viva de control, no un nombre de control ni un identificador serializado.

| Operación | Identificador | Clase |
| --- | --- | --- |
| Get | `widget.get:enabled:boolean` | pure |
| Set | `widget.set:enabled:boolean` | effect |


## Firmas

| Operación | Entradas | Salidas |
| --- | --- | --- |
| Get | `target:control:CanvasPanel\|HorizontalBox\|VerticalBox\|Overlay\|GridPanel\|UniformGridPanel\|WrapBox\|ScrollBox\|WidgetSwitcher\|SizeBox\|ScaleBox\|NamedSlot\|Border\|Button\|TextBlock\|RichTextBlock\|Image\|CheckBox\|Slider\|AudioSource\|VideoSurface\|Waveform\|ProgressBar\|EditableText\|EditableTextBox\|MultilineText\|ComboBox\|Spacer\|InventoryGrid\|ListView\|UserWidget` | `value:boolean` |
| Set | `in:exec`, `target:control:CanvasPanel\|HorizontalBox\|VerticalBox\|Overlay\|GridPanel\|UniformGridPanel\|WrapBox\|ScrollBox\|WidgetSwitcher\|SizeBox\|ScaleBox\|NamedSlot\|Border\|Button\|TextBlock\|RichTextBlock\|Image\|CheckBox\|Slider\|AudioSource\|VideoSurface\|Waveform\|ProgressBar\|EditableText\|EditableTextBox\|MultilineText\|ComboBox\|Spacer\|InventoryGrid\|ListView\|UserWidget`, `value:boolean` | `then:exec` |


## Controles objetivo

[CanvasPanel](../widgets/CanvasPanel.md), [HorizontalBox](../widgets/HorizontalBox.md), [VerticalBox](../widgets/VerticalBox.md), [Overlay](../widgets/Overlay.md), [GridPanel](../widgets/GridPanel.md), [UniformGridPanel](../widgets/UniformGridPanel.md), [WrapBox](../widgets/WrapBox.md), [ScrollBox](../widgets/ScrollBox.md), [WidgetSwitcher](../widgets/WidgetSwitcher.md), [SizeBox](../widgets/SizeBox.md), [ScaleBox](../widgets/ScaleBox.md), [NamedSlot](../widgets/NamedSlot.md), [Border](../widgets/Border.md), [Button](../widgets/Button.md), [TextBlock](../widgets/TextBlock.md), [RichTextBlock](../widgets/RichTextBlock.md), [Image](../widgets/Image.md), [CheckBox](../widgets/CheckBox.md), [Slider](../widgets/Slider.md), [AudioSource](../widgets/AudioSource.md), [VideoSurface](../widgets/VideoSurface.md), [Waveform](../widgets/Waveform.md), [ProgressBar](../widgets/ProgressBar.md), [EditableText](../widgets/EditableText.md), [EditableTextBox](../widgets/EditableTextBox.md), [MultilineText](../widgets/MultilineText.md), [ComboBox](../widgets/ComboBox.md), [Spacer](../widgets/Spacer.md), [InventoryGrid](../widgets/InventoryGrid.md), [ListView](../widgets/ListView.md), [UserWidget](../widgets/UserWidget.md).

Un tipo objetivo compatible es necesario, pero no establece que toda instancia o layout permita la escritura.
