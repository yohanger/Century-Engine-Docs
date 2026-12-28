---
title: "Century Blueprint"
sidebar_position: 4
---

Blueprint is typed graph infrastructure. In this revision the Widget consumer supplies its own operations, references and events. The core does not need to know how the Widget designer renders a control.

![Event graph of the example Widget.](/img/widget-blueprint-en.png)

## Execution and data

Flow pins describe control flow. Data pins carry typed values. Pure operations produce values; effects change external state; latent operations may suspend execution. A connection must match its types: a serializable data type can connect to JSON, color can connect to string, and a control reference must satisfy the destination's allowed control set. Other conversions require explicit operations.

Live references identify instances, animations or controls. They are not ordinary serializable JSON values. A reference to a resource is different from a reference to a mounted instance.

## Compilation and scheduling

Compilation validates graph identities, signatures and connections and reports diagnostics with graph, node and pin context. The program is executed by a cooperative scheduler. In the inspected runtime its defaults are 2048 instructions per budget, 256 contexts and 1,000,000 instructions per execution. A tick advances time and wakes eligible sleepers. Synchronous calls cannot exceed the remaining budget; cancellation detaches pending continuations. Reentrant execution is rejected in the cases checked by the scheduler.

## Connecting an event

For example, a Button event can call a Widget property setter. The event's flow output connects to the setter's execution input, and a reference to the actual target control connects to Target. The value must have the property type. Do not use an arbitrary widget resource as a target control. The example is a conceptual graph; its authoring and execution have not been tested here.

See the [static and derived operation reference](../reference/blueprint/index.md) and [resource-dependent operations](../reference/blueprint/dynamic.md).
