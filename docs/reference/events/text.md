---
title: "Display dialogue"
sidebar_position: 2
---

Presents a dialogue message with optional speaker, voice and style overrides.

Command code: `text`.

Category: Messages.

## Authoring parameters

| Parameter | Selector | Declared options |
| --- | --- | --- |
| `widget` | `ui` | — |
| `speaker` | `text` | — |
| `text` | `textarea` | — |
| `pos` | `select` | `bottom`, `center`, `top`, `float` |
| `playerInput` | `select` | `dialogue`, `free` |
| `seconds` | `number` | — |
| `wait` | `bool` | — |
| `loc` | `lockey` | — |
| `voice` | `audio` | — |
| `voiceAdvance` | `bool` | — |
| `voiceGroup` | `audiogroup` | — |
| `enter` | `select` | (empty), `none`, `fade`, `rise`, `pop`, `slide` |
| `exit` | `select` | (empty), `none`, `fade`, `sink`, `shrink`, `slide` |
| `animTime` | `number` | — |
| `dialogStyle` | `bool` | — |
| `bgColor` | `color` | — |
| `bgAlpha` | `number` | — |
| `borderColor` | `color` | — |
| `borderAlpha` | `number` | — |
| `borderRadius` | `number` | — |
| `textColor` | `color` | — |
| `fontSize` | `number` | — |
| `fontFamily` | `select` | `default`, `monospace`, `serif`, `handwriting`, `pixel` |
| `textAlign` | `select` | `left`, `center`, `right` |
| `textSpeed` | `number` | — |
| `textGradient` | `select` | `none`, `fire`, `ice`, `magic`, `nature`, `gold`, `neon`, `dark`, `rainbow` |
| `textEntrance` | `select` | `none`, `pop`, `fade`, `slide-up`, `slide-down`, `swing` |
| `textAnimation` | `select` | `none`, `wobble`, `shake`, `bounce`, `wave`, `pulse`, `float` |
| `nodeAnimation` | `select` | `none`, `wobble`, `shake`, `bounce`, `pulse`, `float`, `flash` |

The table combines the original command matrix with inspected current registry additions. Parameters are not all visible simultaneously. Defaults not inspected are not inferred.

The optional `widget` selector chooses the dialogue presentation resource. The speaker, text and localization fields do not change the identity of the Widget instance. `playerInput` defaults to `dialogue`: the player stops until the text is dismissed. With `free` the text is a thought: it takes neither keyboard nor mouse, the player keeps moving and it goes away by itself. `seconds` sets how long it stays; `0` uses the text length, or the voice clip when there is one. With `wait` off, the event continues while the thought is still on screen. A new text or a choice replaces the current thought.

## Compilation

Instruction classes recorded by the matrix: `HOST_CALL`, `HALT`. This is not a fixed bytecode listing for every enclosing program.

This instruction delegates the world operation to the engine host. A valid target or resource remains necessary when the command requires one.
