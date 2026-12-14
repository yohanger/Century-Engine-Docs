---
title: "Get / Set scrollOffset"
sidebar_position: 143
---

These operations are generated as a pair by the Widget consumer. The target is a live control reference, not a control name or a serialized identifier.

| Operation | Identifier | Kind |
| --- | --- | --- |
| Get | `widget.get:scrollOffset:number` | pure |
| Set | `widget.set:scrollOffset:number` | effect |


## Signatures

| Operation | Inputs | Outputs |
| --- | --- | --- |
| Get | `target:control:ScrollBox\|InventoryGrid\|ListView` | `value:number` |
| Set | `in:exec`, `target:control:ScrollBox\|InventoryGrid\|ListView`, `value:number` | `then:exec` |


## Target controls

[ScrollBox](../widgets/ScrollBox.md), [InventoryGrid](../widgets/InventoryGrid.md), [ListView](../widgets/ListView.md).

A compatible target type is necessary but does not establish that every particular instance or layout permits the write.
