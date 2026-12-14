---
title: "Get / Set placeholder"
sidebar_position: 179
---

These operations are generated as a pair by the Widget consumer. The target is a live control reference, not a control name or a serialized identifier.

| Operation | Identifier | Kind |
| --- | --- | --- |
| Get | `widget.get:placeholder:string` | pure |
| Set | `widget.set:placeholder:string` | effect |


## Signatures

| Operation | Inputs | Outputs |
| --- | --- | --- |
| Get | `target:control:EditableText\|EditableTextBox\|MultilineText` | `value:string` |
| Set | `in:exec`, `target:control:EditableText\|EditableTextBox\|MultilineText`, `value:string` | `then:exec` |


## Target controls

[EditableText](../widgets/EditableText.md), [EditableTextBox](../widgets/EditableTextBox.md), [MultilineText](../widgets/MultilineText.md).

A compatible target type is necessary but does not establish that every particular instance or layout permits the write.
