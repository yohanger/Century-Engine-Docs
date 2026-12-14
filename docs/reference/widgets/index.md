---
title: "Widget control reference"
sidebar_position: 1
---

A widget control belongs to a resource hierarchy. Child capacity, specialized defaults and Blueprint event signatures are distinct from the scene Widget node. See [Widget layout](../../systems/widgets.md).

| Control | Child capacity | Purpose |
| --- | --- | --- |
| [CanvasPanel](CanvasPanel.md) | Multiple | Layout with anchors, offsets and alignment relative to its parent area. A fixed canvas dimension belongs to the child's slot. |
| [HorizontalBox](HorizontalBox.md) | Multiple | Arranges children along the horizontal axis. Child slots choose auto size or weighted fill. |
| [VerticalBox](VerticalBox.md) | Multiple | Arranges children along the vertical axis. Child slots choose auto size or weighted fill. |
| [Overlay](Overlay.md) | Multiple | Places several child controls over the same parent region. |
| [GridPanel](GridPanel.md) | Multiple | Organizes children by row and column; child slots may span multiple rows or columns. |
| [UniformGridPanel](UniformGridPanel.md) | Multiple | Organizes children by row and column. Its normalized slots have rowSpan and columnSpan equal to one. |
| [WrapBox](WrapBox.md) | Multiple | Groups children in a wrapping layout. Spacing belongs to this container. |
| [ScrollBox](ScrollBox.md) | Multiple | Hosts content with a nonnegative scroll offset. |
| [WidgetSwitcher](WidgetSwitcher.md) | Multiple | Selects a child presentation using an active child index. |
| [SizeBox](SizeBox.md) | 1 | Wraps one control and participates in dimension ownership. Unlike most panels with children, its width and height may be explicitly edited when the parent layout permits them. |
| [ScaleBox](ScaleBox.md) | 1 | Wraps a single child for scaled presentation. The parent layout remains relevant to dimension edits. |
| [NamedSlot](NamedSlot.md) | 1 | Provides a single-child composition slot. |
| [Border](Border.md) | 1 | Wraps one child in a visual border container. |
| [Button](Button.md) | 1 | Interactive button with text and optional child content. Its type is eligible for keyboard focus. |
| [TextBlock](TextBlock.md) | 0 | Displays text. Use text properties for presentation rather than a child control. |
| [RichTextBlock](RichTextBlock.md) | 0 | Displays rich text. The model permits the followDialog property specifically for this type. |
| [Image](Image.md) | 0 | Displays an image resource. Supported fit values are contain, cover, fill, none and scale-down; invalid values normalize to contain. |
| [CheckBox](CheckBox.md) | 0 | Represents a Boolean choice with a checked state and optional text. Its type is focusable. |
| [Slider](Slider.md) | 0 | Represents a numeric control. The model forces max to be at least min, clamps value to that interval and normalizes step to a nonnegative value. |
| [AudioSource](AudioSource.md) | 0 | Provides a widget-owned audio source. Volume is clamped to 0–1; loop and muted are Boolean. It is not a scene Audio node. |
| [VideoSurface](VideoSurface.md) | 0 | Presents video content with media settings. Fit follows the image options; volume is clamped to 0–1. |
| [Waveform](Waveform.md) | 0 | Visualizes audio using a source control. The column count is rounded and clamped between 16 and 512. The Blueprint source must be an AudioSource belonging to the same widget instance. |
| [ProgressBar](ProgressBar.md) | 0 | Displays normalized progress; its value is clamped to the interval from zero to one. |
| [EditableText](EditableText.md) | 0 | Editable textual control with an initial value and placeholder. Supports focus. |
| [EditableTextBox](EditableTextBox.md) | 0 | Editable text box with initial value and placeholder. Supports focus. |
| [MultilineText](MultilineText.md) | 0 | Editable multiline text with a placeholder. Supports focus. |
| [ComboBox](ComboBox.md) | 0 | Represents a selection from a list of options. The model converts array options to strings; non-array input becomes an empty list. |
| [Spacer](Spacer.md) | 0 | Occupies layout space without child controls. |
| [InventoryGrid](InventoryGrid.md) | 0 | Presents inventory slots. The model supports local or host inventory. Host-owned items are not editable through the local items property. Slots are clamped to 1–120, cellMin to 24–512 and gap to 0–64. |
| [ListView](ListView.md) | 0 | Presents a collection using rows or projected layout and an optional item template. Row height is at least one; selectedIndex is clamped from -1 through the last item. |
| [UserWidget](UserWidget.md) | 0 | References a reusable widget resource. The nested resource owns its controls; the referencing UserWidget has no direct child slots in this descriptor. |

[Common model properties](common-properties.md)
