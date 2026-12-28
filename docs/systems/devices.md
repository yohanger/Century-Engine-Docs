---
title: "In-game phone and PC"
sidebar_position: 17
---

Century includes a fictional phone and PC that the player can use inside the game. Their content is controlled with JavaScript or Blueprint nodes, and it is stored in saved games.

## Phone

The phone enters from the right side of the screen. In a new project it opens with **Tab** (the `ui_phone` action of the Input Map): it opens the chat being notified or, if there is none, the home screen. An older project keeps its configuration: assign the widget to the `phone` role of the GameManager and the key in Input Map.

![The phone over the running example, with two unread messages.](/img/game-phone-en.png)

```js
game.messages.send('ana', 'Did you arrive safely?', { name: 'Ana' })
game.messages.send('ana', 'Look at this', { image: 'beach.jpg' })
game.messages.typing('ana')

game.phone.app('camera', { name: 'Camera', widget: 'Camera', color: '#8e8e93' })
game.phone.open('camera')
```

When the player is not reading that chat, the message shows a notification. With `key` instead of text, Localization is used and the history follows the game language; what the player types is not translated.

An app widget is designed at **375 × 667** and its first 20 px belong to the status bar. The home screen holds 24 apps and the dock holds 4. An app without a widget only emits the `phoneApp` signal.

## PC

**Game → Add PC to Scene** creates a complete monitor. If a model is selected, it adds only the screen to that model. You can also start from the native PC prefab and replace the content of its “Modelo” node.

The desktop measures 1024 × 768 and holds four windows; a fifth closes the one at the back. Every screen in the scene shows the same PC. When the player uses it, the camera moves closer and the mouse is released; `Esc` or the shut down button leaves it.

![The PC in use during Play, with Minesweeper open.](/img/game-pc-en.png)

```js
game.pc.app('notes', { name: 'Notes', widget: 'Notes', width: 480, height: 360 })
game.pc.files.add('Documentos/key.txt', { text: 'The code is 1987' })
await game.pc.use()          // continues when the player leaves
```

| Included program | Use |
| --- | --- |
| Messages | The same chats as the phone. |
| Explorer and recycle bin | Folders Documentos, Imagenes and Videos; text, images and videos. |
| Truitch | Fictional streams with video and chat. It does not connect to the internet. |
| Minesweeper | Its own game; it is the only thing that is not saved. |

```js
game.truitch.live({ channel: 'marta_dev', title: 'My first game', video: 'stream.mp4', viewers: 1284 })
game.truitch.chat('pixel_ana', 'Hello everyone!', { badge: 'sub' })
game.truitch.open({ max: true })
```

A video on a world screen has a performance cost. Use videos of moderate resolution and measure on your target computer.

## Signals

| Signal | When it is emitted |
| --- | --- |
| `chatMessage`, `chatOpened` | The player replies in a chat, or opens one. |
| `phoneApp`, `pcApp` | Use of a phone app or a PC program. |
| `pcFile` | File opened, deleted or restored, or bin emptied. |
| `pcGame` | Minesweeper. |
| `truitchMessage`, `truitchFollow`, `truitchEnded` | Player message, follow button and end of the video. |

Listen with `game.on(name, fn)` or with Blueprint signal nodes. The operations are in the Messages, Phone, PC and Truitch categories of the [Blueprint reference](../reference/blueprint/index.md).

References: [MessagesApi](../reference/api/messages.md), [PhoneApi](../reference/api/phone.md), [PcApi](../reference/api/pc.md) and [TruitchApi](../reference/api/truitch.md).

> **Not verified.** The phone and PC were tested in the desktop editor, not in an exported game. Check your export before distributing it.
