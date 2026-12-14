---
title: "Get / Set waveColor"
sidebar_position: 177
---

These operations are generated as a pair by the Widget consumer. The target is a live control reference, not a control name or a serialized identifier.

| Operation | Identifier | Kind |
| --- | --- | --- |
| Get | `widget.get:waveColor:string` | pure |
| Set | `widget.set:waveColor:string` | effect |


## Signatures

| Operation | Inputs | Outputs |
| --- | --- | --- |
| Get | `target:control:Waveform` | `value:string` |
| Set | `in:exec`, `target:control:Waveform`, `value:string` | `then:exec` |


## Target controls

[Waveform](../widgets/Waveform.md).

A compatible target type is necessary but does not establish that every particular instance or layout permits the write.
