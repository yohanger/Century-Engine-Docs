---
title: "Get / Set gap"
sidebar_position: 185
---

These operations are generated as a pair by the Widget consumer. The target is a live control reference, not a control name or a serialized identifier.

| Operation | Identifier | Kind |
| --- | --- | --- |
| Get | `widget.get:gap:number` | pure |
| Set | `widget.set:gap:number` | effect |


## Signatures

| Operation | Inputs | Outputs |
| --- | --- | --- |
| Get | `target:control:InventoryGrid` | `value:number` |
| Set | `in:exec`, `target:control:InventoryGrid`, `value:number` | `then:exec` |


## Target controls

[InventoryGrid](../widgets/InventoryGrid.md).

A compatible target type is necessary but does not establish that every particular instance or layout permits the write.
