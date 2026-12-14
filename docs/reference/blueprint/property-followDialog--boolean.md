---
title: "Get / Set followDialog"
sidebar_position: 158
---

These operations are generated as a pair by the Widget consumer. The target is a live control reference, not a control name or a serialized identifier.

| Operation | Identifier | Kind |
| --- | --- | --- |
| Get | `widget.get:followDialog:boolean` | pure |
| Set | `widget.set:followDialog:boolean` | effect |


## Signatures

| Operation | Inputs | Outputs |
| --- | --- | --- |
| Get | `target:control:RichTextBlock` | `value:boolean` |
| Set | `in:exec`, `target:control:RichTextBlock`, `value:boolean` | `then:exec` |


## Target controls

[RichTextBlock](../widgets/RichTextBlock.md).

A compatible target type is necessary but does not establish that every particular instance or layout permits the write.
