---
title: "Century Events"
sidebar_position: 2
---

## Events as narrative logic

An Event combines pages, conditions, triggers and commands. The graphical representation alone does not execute a page. Conditions determine eligibility; triggers determine whether execution may begin. Use switches for discrete state, variables for values and self-switches for state associated with an event.

![The key event of the example in the Event Editor.](/img/event-editor-en.png)

| Trigger | Eligibility in the inspected policies |
| --- | --- |
| Automatic | Available page and no foreground execution occupying the slot. |
| Parallel | Available page and not already running. |
| Signal | Available page, not running, matching signal name (trimmed and case-insensitive). |
| Input | Available page, valid input and satisfied gaze requirement. |
| Action | Available page, enabled source, within reach and satisfied gaze requirement. |

A page is unavailable if erased, disabled, held, stashed or otherwise not enabled. Look and touch contact also track gaze duration and spatial conditions. Page conditions include switches, numeric variable comparisons, self-switches, item and actor possession and script expressions. Errors in script page conditions are reported and the condition is false.

## Compilation and cooperative execution

Editable command lists compile into immutable programs. Instructions use numeric opcodes and reference a constant pool; source information identifies the originating command. The VM executes logical instructions and delegates world operations to the host. A delay or host operation can suspend an execution while other contexts advance.

The instruction budget is renewed on each VM tick. This is not a JavaScript security sandbox: the VM cannot preempt arbitrary synchronous project code. Cancellation invalidates pending continuations; externally started operations must cooperate to stop.

The default instruction budget of the Events VM is 2048. Debug inspection and breakpoints are programmatic; no visual debugger is implied. A successful compilation does not prove the effect of a command on a particular physical scene.

## Example design: a locked door

Use a switch for whether the key has been obtained. An Action event can choose between showing a message and initiating the door animation. If the animation is intended to finish before the next action, use the command's wait option where supported. Keep the visual door and its collider consistent through the physical system; do not assume that hiding the mesh disables its collision.

This example describes the design, not an executed project fixture. See the [command reference](../reference/events/index.md) for the exact command identifiers and parameter metadata, and the [execution chapter](../fundamentals/execution-order.md) for update timing.
