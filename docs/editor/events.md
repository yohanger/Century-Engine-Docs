---
title: "Working with the Event Editor"
sidebar_position: 5
---

An Event node holds narrative pages. Select or open an Event in the editor to work on its pages. The three columns describe the current page, not three separate events.

![Event Editor: page tabs, conditions, behavior and commands. Schematic, not a screenshot.](/img/event-editor-en.svg)

1. The page tabs select the page to edit. Creating another page does not by itself make it eligible during play.
2. The left column contains conditions and the graphic preview. Conditions such as switches, items and self-switches determine whether the page can be selected.
3. The middle column configures autonomous movement, physics, options, trigger and gaze. An Action trigger requires an eligible interaction; an Automatic trigger can repeat while the page remains eligible.
4. The right column is the ordered command list. Use Insert Command to open the categorized picker, search for the command and confirm its parameters. Edit or reorder selected commands here.
5. The diagnostics footer indicates compilation problems. Read the original error and locate the command or field rather than creating a second event to work around it.

## A note that can be read twice

Create a new Event and leave its first page eligible. Select Action as its trigger and configure the interaction reach. Insert Display dialogue (`text`), set its text to “The door is locked.” and confirm. If no presentation resource is configured, configure the dialogue Widget in GameManager or select the optional Widget on the command. Save the event and the project. In Play, approach the event, aim if required, and activate the mapped interaction action. Finish the dialogue and interact again. Both interactions should present the same message: nothing in this command changes the event's eligibility.

To make the note behave differently after reading, insert Self Switch (`selfSwitch`) after the dialogue, set A on, then create a second page with A as a condition and a different message. Check the selected page and its eligibility in the editor. This illustrates why narrative progression is a state change, not a duplicate event.

See [Event commands](../reference/events/index.md) and [Events execution](../systems/events.md). This walkthrough is source-derived; it is not a recorded playthrough.
