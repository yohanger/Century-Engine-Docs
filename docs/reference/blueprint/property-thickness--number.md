---
title: "Get / Set thickness"
sidebar_position: 253
---

These operations are generated as a pair by the Widget consumer. The target is a live control reference, not a control name or a serialized identifier.

| Operation | Identifier | Kind |
| --- | --- | --- |
| Get | `widget.get:thickness:number` | pure |
| Set | `widget.set:thickness:number` | effect |


## Signatures

| Operation | Inputs | Outputs |
| --- | --- | --- |
| Get | `target:control:ProgressBar` | `value:number` |
| Set | `in:exec`, `target:control:ProgressBar`, `value:number` | `then:exec` |


## Target controls

[ProgressBar](../widgets/ProgressBar.md).

A compatible target type is necessary but does not establish that every particular instance or layout permits the write.
