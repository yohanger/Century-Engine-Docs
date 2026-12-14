---
title: "Get / Set items"
sidebar_position: 182
---

These operations are generated as a pair by the Widget consumer. The target is a live control reference, not a control name or a serialized identifier.

| Operation | Identifier | Kind |
| --- | --- | --- |
| Get | `widget.get:items:array` | pure |
| Set | `widget.set:items:array` | effect |


## Signatures

| Operation | Inputs | Outputs |
| --- | --- | --- |
| Get | `target:control:InventoryGrid\|ListView` | `value:array` |
| Set | `in:exec`, `target:control:InventoryGrid\|ListView`, `value:array` | `then:exec` |


## Target controls

[InventoryGrid](../widgets/InventoryGrid.md), [ListView](../widgets/ListView.md).

A compatible target type is necessary but does not establish that every particular instance or layout permits the write.
