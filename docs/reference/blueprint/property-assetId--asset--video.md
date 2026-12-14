---
title: "Get / Set assetId"
sidebar_position: 175
---

These operations are generated as a pair by the Widget consumer. The target is a live control reference, not a control name or a serialized identifier.

| Operation | Identifier | Kind |
| --- | --- | --- |
| Get | `widget.get:assetId:asset:video` | pure |
| Set | `widget.set:assetId:asset:video` | effect |


## Signatures

| Operation | Inputs | Outputs |
| --- | --- | --- |
| Get | `target:control:VideoSurface` | `value:asset:video` |
| Set | `in:exec`, `target:control:VideoSurface`, `value:asset:video` | `then:exec` |


## Target controls

[VideoSurface](../widgets/VideoSurface.md).

A compatible target type is necessary but does not establish that every particular instance or layout permits the write.
