---
title: "Call script function"
sidebar_position: 86
---

Requests a named script function with configured arguments.

Command code: `callFn`.

Category: Advanced.

## Authoring parameters

| Parameter | Selector | Declared options |
| --- | --- | --- |
| `name` | `text` | — |
| `args` | `text` | — |

The table combines the original command matrix with inspected current registry additions. Parameters are not all visible simultaneously. Defaults not inspected are not inferred.

## Compilation

Instruction classes recorded by the matrix: `HOST_CALL`, `HALT`. This is not a fixed bytecode listing for every enclosing program.

This instruction delegates the world operation to the engine host. A valid target or resource remains necessary when the command requires one.
