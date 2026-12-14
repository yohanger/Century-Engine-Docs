---
title: "Get / Set fillColor"
sidebar_position: 168
---

These operations are generated as a pair by the Widget consumer. The target is a live control reference, not a control name or a serialized identifier.

| Operation | Identifier | Kind |
| --- | --- | --- |
| Get | `widget.get:fillColor:string` | pure |
| Set | `widget.set:fillColor:string` | effect |


## Signatures

| Operation | Inputs | Outputs |
| --- | --- | --- |
| Get | `target:control:Slider\|ProgressBar` | `value:string` |
| Set | `in:exec`, `target:control:Slider\|ProgressBar`, `value:string` | `then:exec` |


## Target controls

[Slider](../widgets/Slider.md), [ProgressBar](../widgets/ProgressBar.md).

A compatible target type is necessary but does not establish that every particular instance or layout permits the write.
