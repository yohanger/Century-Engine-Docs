---
title: "Get / Set min"
sidebar_position: 163
---

These operations are generated as a pair by the Widget consumer. The target is a live control reference, not a control name or a serialized identifier.

| Operation | Identifier | Kind |
| --- | --- | --- |
| Get | `widget.get:min:number` | pure |
| Set | `widget.set:min:number` | effect |


## Signatures

| Operation | Inputs | Outputs |
| --- | --- | --- |
| Get | `target:control:Slider` | `value:number` |
| Set | `in:exec`, `target:control:Slider`, `value:number` | `then:exec` |


## Target controls

[Slider](../widgets/Slider.md).

A compatible target type is necessary but does not establish that every particular instance or layout permits the write.
