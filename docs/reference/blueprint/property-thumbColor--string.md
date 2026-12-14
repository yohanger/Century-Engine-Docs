---
title: "Get / Set thumbColor"
sidebar_position: 169
---

These operations are generated as a pair by the Widget consumer. The target is a live control reference, not a control name or a serialized identifier.

| Operation | Identifier | Kind |
| --- | --- | --- |
| Get | `widget.get:thumbColor:string` | pure |
| Set | `widget.set:thumbColor:string` | effect |


## Signatures

| Operation | Inputs | Outputs |
| --- | --- | --- |
| Get | `target:control:Slider` | `value:string` |
| Set | `in:exec`, `target:control:Slider`, `value:string` | `then:exec` |


## Target controls

[Slider](../widgets/Slider.md).

A compatible target type is necessary but does not establish that every particular instance or layout permits the write.
