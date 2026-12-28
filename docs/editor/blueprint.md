---
title: "Blueprint authoring"
sidebar_position: 3
---

Century Blueprint separates execution wires from typed data wires. Level Widget Blueprint consumes this infrastructure. A graph node is not a scene node, and a reference to a control is not its name as text.

Open a Widget resource and switch from Designer to Blueprint. Shift+A opens the operation catalog at the cursor. Dragging from a pin filters compatible operations. Drag a control from Hierarchy to create a reference or an event as appropriate. Execution wires are white; data wires use their type color.

### Example: change a label after clicking a button

1. In Designer, create Button and TextBlock controls. Give them distinct names.
2. In Blueprint, create the button's click event and a reference to the TextBlock.
3. Add Set Text (`widget.set:text:string`). Connect the event's `then` output to `in`. Connect the TextBlock reference `value` output to `target` and enter the desired string in the value input.
4. Compile, read Console, and save. When this Widget is mounted interactively, clicking the button should change that instance's label.

![Blueprint of the example Widget: a signal changes the status text.](/img/widget-blueprint-en.png)

Set Width and Set Height are distinct from Set Value. Set Value requires a compatible target and value type; changing the width of a Button is a layout operation. A text or serialized ID cannot replace the typed live reference.

Alt disconnects. Shift on an attached pin transfers a connection transactionally; the old connection remains until a compatible replacement is confirmed. Double-click a wire to insert a typed Reroute. Execution and data cycles are rejected; use structured iteration for loops. An incompatible cable is not repaired by coercing arbitrary types.

Compile checks the graph document, but does not save. Save uses the editor's confirmed persistence. A compile result and a saved checkpoint are independent; inspect the resource, graph, node and pin in any compiler diagnostic. Refer to the [operation catalog](../reference/blueprint/index.md) and [resource-dependent operations](../reference/blueprint/dynamic.md). The example is a documented exercise; its execution has not been certified.
