---
title: "Get / Set dialogueBox"
sidebar_position: 127
---

These operations are generated as a pair by the Widget consumer. The target is a live control reference, not a control name or a serialized identifier.

| Operation | Identifier | Kind |
| --- | --- | --- |
| Get | `widget.get:dialogueBox:boolean` | pure |
| Set | `widget.set:dialogueBox:boolean` | effect |


## Signatures

| Operation | Inputs | Outputs |
| --- | --- | --- |
| Get | `target:control:CanvasPanel\|HorizontalBox\|VerticalBox\|Overlay\|GridPanel\|UniformGridPanel\|WrapBox\|ScrollBox\|WidgetSwitcher\|SizeBox\|ScaleBox\|NamedSlot\|Border\|Button` | `value:boolean` |
| Set | `in:exec`, `target:control:CanvasPanel\|HorizontalBox\|VerticalBox\|Overlay\|GridPanel\|UniformGridPanel\|WrapBox\|ScrollBox\|WidgetSwitcher\|SizeBox\|ScaleBox\|NamedSlot\|Border\|Button`, `value:boolean` | `then:exec` |


## Target controls

[CanvasPanel](../widgets/CanvasPanel.md), [HorizontalBox](../widgets/HorizontalBox.md), [VerticalBox](../widgets/VerticalBox.md), [Overlay](../widgets/Overlay.md), [GridPanel](../widgets/GridPanel.md), [UniformGridPanel](../widgets/UniformGridPanel.md), [WrapBox](../widgets/WrapBox.md), [ScrollBox](../widgets/ScrollBox.md), [WidgetSwitcher](../widgets/WidgetSwitcher.md), [SizeBox](../widgets/SizeBox.md), [ScaleBox](../widgets/ScaleBox.md), [NamedSlot](../widgets/NamedSlot.md), [Border](../widgets/Border.md), [Button](../widgets/Button.md).

A compatible target type is necessary but does not establish that every particular instance or layout permits the write.
