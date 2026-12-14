---
title: "Get / Set selectedBackground"
sidebar_position: 192
---

These operations are generated as a pair by the Widget consumer. The target is a live control reference, not a control name or a serialized identifier.

| Operation | Identifier | Kind |
| --- | --- | --- |
| Get | `widget.get:selectedBackground:string` | pure |
| Set | `widget.set:selectedBackground:string` | effect |


## Signatures

| Operation | Inputs | Outputs |
| --- | --- | --- |
| Get | `target:control:ListView` | `value:string` |
| Set | `in:exec`, `target:control:ListView`, `value:string` | `then:exec` |


## Target controls

[ListView](../widgets/ListView.md).

A compatible target type is necessary but does not establish that every particular instance or layout permits the write.
