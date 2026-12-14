---
title: "Get / Set checked"
sidebar_position: 162
---

These operations are generated as a pair by the Widget consumer. The target is a live control reference, not a control name or a serialized identifier.

| Operation | Identifier | Kind |
| --- | --- | --- |
| Get | `widget.get:checked:boolean` | pure |
| Set | `widget.set:checked:boolean` | effect |


## Signatures

| Operation | Inputs | Outputs |
| --- | --- | --- |
| Get | `target:control:CheckBox` | `value:boolean` |
| Set | `in:exec`, `target:control:CheckBox`, `value:boolean` | `then:exec` |


## Target controls

[CheckBox](../widgets/CheckBox.md).

A compatible target type is necessary but does not establish that every particular instance or layout permits the write.
