---
title: "Get / Set fit"
sidebar_position: 160
---

These operations are generated as a pair by the Widget consumer. The target is a live control reference, not a control name or a serialized identifier.

| Operation | Identifier | Kind |
| --- | --- | --- |
| Get | `widget.get:fit:string` | pure |
| Set | `widget.set:fit:string` | effect |


## Signatures

| Operation | Inputs | Outputs |
| --- | --- | --- |
| Get | `target:control:Image\|VideoSurface` | `value:string` |
| Set | `in:exec`, `target:control:Image\|VideoSurface`, `value:string` | `then:exec` |


## Target controls

[Image](../widgets/Image.md), [VideoSurface](../widgets/VideoSurface.md).

A compatible target type is necessary but does not establish that every particular instance or layout permits the write.
