---
title: "Get / Set slotBorder"
sidebar_position: 265
---

These operations are generated as a pair by the Widget consumer. The target is a live control reference, not a control name or a serialized identifier.

| Operation | Identifier | Kind |
| --- | --- | --- |
| Get | `widget.get:slotBorder:string` | pure |
| Set | `widget.set:slotBorder:string` | effect |


## Signatures

| Operation | Inputs | Outputs |
| --- | --- | --- |
| Get | `target:control:InventoryGrid` | `value:string` |
| Set | `in:exec`, `target:control:InventoryGrid`, `value:string` | `then:exec` |


## Target controls

[InventoryGrid](../widgets/InventoryGrid.md).

A compatible target type is necessary but does not establish that every particular instance or layout permits the write.
