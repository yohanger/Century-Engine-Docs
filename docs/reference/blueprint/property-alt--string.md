---
title: "Get / Set alt"
sidebar_position: 161
---

These operations are generated as a pair by the Widget consumer. The target is a live control reference, not a control name or a serialized identifier.

| Operation | Identifier | Kind |
| --- | --- | --- |
| Get | `widget.get:alt:string` | pure |
| Set | `widget.set:alt:string` | effect |


## Signatures

| Operation | Inputs | Outputs |
| --- | --- | --- |
| Get | `target:control:Image` | `value:string` |
| Set | `in:exec`, `target:control:Image`, `value:string` | `then:exec` |


## Target controls

[Image](../widgets/Image.md).

A compatible target type is necessary but does not establish that every particular instance or layout permits the write.
