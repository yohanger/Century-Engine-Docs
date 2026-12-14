---
title: "Get / Set muted"
sidebar_position: 173
---

These operations are generated as a pair by the Widget consumer. The target is a live control reference, not a control name or a serialized identifier.

| Operation | Identifier | Kind |
| --- | --- | --- |
| Get | `widget.get:muted:boolean` | pure |
| Set | `widget.set:muted:boolean` | effect |


## Signatures

| Operation | Inputs | Outputs |
| --- | --- | --- |
| Get | `target:control:AudioSource\|VideoSurface` | `value:boolean` |
| Set | `in:exec`, `target:control:AudioSource\|VideoSurface`, `value:boolean` | `then:exec` |


## Target controls

[AudioSource](../widgets/AudioSource.md), [VideoSurface](../widgets/VideoSurface.md).

A compatible target type is necessary but does not establish that every particular instance or layout permits the write.
