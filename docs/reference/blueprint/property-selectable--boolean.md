---
title: "Get / Set selectable"
sidebar_position: 189
---

These operations are generated as a pair by the Widget consumer. The target is a live control reference, not a control name or a serialized identifier.

| Operation | Identifier | Kind |
| --- | --- | --- |
| Get | `widget.get:selectable:boolean` | pure |
| Set | `widget.set:selectable:boolean` | effect |


## Signatures

| Operation | Inputs | Outputs |
| --- | --- | --- |
| Get | `target:control:ListView` | `value:boolean` |
| Set | `in:exec`, `target:control:ListView`, `value:boolean` | `then:exec` |


## Target controls

[ListView](../widgets/ListView.md).

A compatible target type is necessary but does not establish that every particular instance or layout permits the write.
