---
title: "Get / Set assetId"
sidebar_position: 159
---

These operations are generated as a pair by the Widget consumer. The target is a live control reference, not a control name or a serialized identifier.

| Operation | Identifier | Kind |
| --- | --- | --- |
| Get | `widget.get:assetId:asset:texture` | pure |
| Set | `widget.set:assetId:asset:texture` | effect |


## Signatures

| Operation | Inputs | Outputs |
| --- | --- | --- |
| Get | `target:control:Image` | `value:asset:texture` |
| Set | `in:exec`, `target:control:Image`, `value:asset:texture` | `then:exec` |


## Target controls

[Image](../widgets/Image.md).

A compatible target type is necessary but does not establish that every particular instance or layout permits the write.
