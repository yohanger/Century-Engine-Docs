---
title: "Get / Set activeIndex"
sidebar_position: 144
---

These operations are generated as a pair by the Widget consumer. The target is a live control reference, not a control name or a serialized identifier.

| Operation | Identifier | Kind |
| --- | --- | --- |
| Get | `widget.get:activeIndex:number` | pure |
| Set | `widget.set:activeIndex:number` | effect |


## Signatures

| Operation | Inputs | Outputs |
| --- | --- | --- |
| Get | `target:control:WidgetSwitcher` | `value:number` |
| Set | `in:exec`, `target:control:WidgetSwitcher`, `value:number` | `then:exec` |


## Target controls

[WidgetSwitcher](../widgets/WidgetSwitcher.md).

A compatible target type is necessary but does not establish that every particular instance or layout permits the write.
