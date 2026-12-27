---
title: "Get / Set shape"
sidebar_position: 252
---

These operations are generated as a pair by the Widget consumer. The target is a live control reference, not a control name or a serialized identifier.

| Operation | Identifier | Kind |
| --- | --- | --- |
| Get | `widget.get:shape:string` | pure |
| Set | `widget.set:shape:string` | effect |


## Signatures

| Operation | Inputs | Outputs |
| --- | --- | --- |
| Get | `target:control:ProgressBar` | `value:string` |
| Set | `in:exec`, `target:control:ProgressBar`, `value:string` | `then:exec` |


## Target controls

[ProgressBar](../widgets/ProgressBar.md).

A compatible target type is necessary but does not establish that every particular instance or layout permits the write.
