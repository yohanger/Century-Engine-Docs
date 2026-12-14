---
title: "Get / Set max"
sidebar_position: 164
---

These operations are generated as a pair by the Widget consumer. The target is a live control reference, not a control name or a serialized identifier.

| Operation | Identifier | Kind |
| --- | --- | --- |
| Get | `widget.get:max:number` | pure |
| Set | `widget.set:max:number` | effect |


## Signatures

| Operation | Inputs | Outputs |
| --- | --- | --- |
| Get | `target:control:Slider` | `value:number` |
| Set | `in:exec`, `target:control:Slider`, `value:number` | `then:exec` |


## Target controls

[Slider](../widgets/Slider.md).

A compatible target type is necessary but does not establish that every particular instance or layout permits the write.
