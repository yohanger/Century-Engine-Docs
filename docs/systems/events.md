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

## Show a book

Use **Show Book** for books, notes and files that the player reads at their own pace. The player stays still while it is open and recovers control when it closes.

![A book page: the illustration fills the screen and the text appears over it.](/img/event-book-en.png)

1. In the Event Editor, choose **Insert Command… > Messages > Show Book**.
2. Write the title and, for each page, its text and its image. Import the illustrations as textures first.
3. Leave the image empty to keep the previous illustration. This lets several texts pass over the same drawing.
4. Optionally choose a page turn sound.

| Input | Action in the Input Map | Result |
| --- | --- | --- |
| A, Left | `ui_left` | Previous page |
| D, Right | `ui_right` | Next page |
| E, Enter, Space | `interact` | Next page |
| Escape, Backspace | `ui_cancel` | Close the book |

The on-screen arrows and the close button do the same with the mouse. Going forward from the last page also closes the book. These actions are shared with the menus, so reassigning them changes both. See [Input Map](input.md).

The text band holds about four lines at the default size; split long texts into several pages. To change the look, duplicate `Book.widget` from `Assets/Engine Data Source/Widgets`, edit the copy and select it in the command, or assign it to the `book` role to use it in the whole project.

## Example design: a locked door

Use a switch for whether the key has been obtained. An Action event can choose between showing a message and initiating the door animation. If the animation is intended to finish before the next action, use the command's wait option where supported. Keep the visual door and its collider consistent through the physical system; do not assume that hiding the mesh disables its collision.

This example describes the design, not an executed project fixture. See the [command reference](../reference/events/index.md) for the exact command identifiers and parameter metadata, and the [execution chapter](../fundamentals/execution-order.md) for update timing.
