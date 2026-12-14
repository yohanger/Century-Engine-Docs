---
title: "Get / Set audioGroup"
sidebar_position: 174
---

These operations are generated as a pair by the Widget consumer. The target is a live control reference, not a control name or a serialized identifier.

| Operation | Identifier | Kind |
| --- | --- | --- |
| Get | `widget.get:audioGroup:string` | pure |
| Set | `widget.set:audioGroup:string` | effect |


## Signatures

| Operation | Inputs | Outputs |
| --- | --- | --- |
| Get | `target:control:AudioSource\|VideoSurface` | `value:string` |
| Set | `in:exec`, `target:control:AudioSource\|VideoSurface`, `value:string` | `then:exec` |


## Target controls

[AudioSource](../widgets/AudioSource.md), [VideoSurface](../widgets/VideoSurface.md).

A compatible target type is necessary but does not establish that every particular instance or layout permits the write.
