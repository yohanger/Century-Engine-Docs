---
title: "Display book"
sidebar_position: 88
---

Opens a book of illustrated pages that the player turns and closes.

Command code: `book`.

Category: Messages.

## Authoring parameters

| Parameter | Selector | Declared options |
| --- | --- | --- |
| `widget` | `ui` | — |
| `title` | `text` | — |
| `pages` | `list` | — |
| `sound` | `audio` | — |

The table combines the original command matrix with inspected current registry additions. Parameters are not all visible simultaneously. Defaults not inspected are not inferred.

Each entry of `pages` has `text`, `image` (a texture) and `loc` (localization key). The image fills the screen and the text appears over it. A page without an image keeps the previous illustration; a page without text shows only the image; a page with neither is skipped. The event stops with an error if no page has content. The event waits until the book is closed: with `ui_cancel`, with the close button or by going forward from the last page. `ui_left` and `ui_right` turn the pages and `interact` goes forward. `sound` plays on each turn. The optional `widget` selector chooses the presentation; when empty, the project's `book` role is used. See [Show a book](../../systems/events.md#show-a-book).

## Compilation

Instruction classes recorded by the matrix: `HOST_CALL`, `HALT`. This is not a fixed bytecode listing for every enclosing program.

This instruction delegates the world operation to the engine host. A valid target or resource remains necessary when the command requires one.
