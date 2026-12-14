---
title: "Get / Set dialogueBox"
sidebar_position: 127
---

El consumidor Widget genera estas operaciones como pareja. Target es una referencia viva de control, no un nombre de control ni un identificador serializado.

| Operación | Identificador | Clase |
| --- | --- | --- |
| Get | `widget.get:dialogueBox:boolean` | pure |
| Set | `widget.set:dialogueBox:boolean` | effect |


## Firmas

| Operación | Entradas | Salidas |
| --- | --- | --- |
| Get | `target:control:CanvasPanel\|HorizontalBox\|VerticalBox\|Overlay\|GridPanel\|UniformGridPanel\|WrapBox\|ScrollBox\|WidgetSwitcher\|SizeBox\|ScaleBox\|NamedSlot\|Border\|Button` | `value:boolean` |
| Set | `in:exec`, `target:control:CanvasPanel\|HorizontalBox\|VerticalBox\|Overlay\|GridPanel\|UniformGridPanel\|WrapBox\|ScrollBox\|WidgetSwitcher\|SizeBox\|ScaleBox\|NamedSlot\|Border\|Button`, `value:boolean` | `then:exec` |


## Controles objetivo

[CanvasPanel](../widgets/CanvasPanel.md), [HorizontalBox](../widgets/HorizontalBox.md), [VerticalBox](../widgets/VerticalBox.md), [Overlay](../widgets/Overlay.md), [GridPanel](../widgets/GridPanel.md), [UniformGridPanel](../widgets/UniformGridPanel.md), [WrapBox](../widgets/WrapBox.md), [ScrollBox](../widgets/ScrollBox.md), [WidgetSwitcher](../widgets/WidgetSwitcher.md), [SizeBox](../widgets/SizeBox.md), [ScaleBox](../widgets/ScaleBox.md), [NamedSlot](../widgets/NamedSlot.md), [Border](../widgets/Border.md), [Button](../widgets/Button.md).

Un tipo objetivo compatible es necesario, pero no establece que toda instancia o layout permita la escritura.
