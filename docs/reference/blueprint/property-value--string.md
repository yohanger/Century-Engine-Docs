---
title: "Get / Set value"
sidebar_position: 181
---

These operations are generated as a pair by the Widget consumer. The target is a live control reference, not a control name or a serialized identifier.

| Operation | Identifier | Kind |
| --- | --- | --- |
| Get | `widget.get:value:string` | pure |
| Set | `widget.set:value:string` | effect |


## Signatures

| Operation | Inputs | Outputs |
| --- | --- | --- |
| Get | `target:control:ComboBox` | `value:string` |
| Set | `in:exec`, `target:control:ComboBox`, `value:string` | `then:exec` |


## Target controls

[ComboBox](../widgets/ComboBox.md).

A compatible target type is necessary but does not establish that every particular instance or layout permits the write.
