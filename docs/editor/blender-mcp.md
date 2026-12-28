---
title: "Create models, textures and shaders with Claude"
sidebar_position: 7
---

The **Blender MCP** window creates content from a description and places it in your project. Open it from **Game → Create models, textures and shaders (Blender MCP)…**. It is only available in the desktop editor.

![Blender MCP window before starting a conversation.](/img/blender-window-en.png)

| You can request | Saved in |
| --- | --- |
| Models, with moving parts and animations | `Assets/Models/Blender` and the scene |
| Textures, images with transparency and skies | `Assets/Textures` and `Assets/Materials` |
| Surface shaders | `Assets/Shaders` and `Assets/Materials` |

Models need **Blender** installed. If Century does not find it, choose its location in Settings. Textures and shaders are drawn by the editor itself.

## Two ways to use it

**From the window.** It needs your Claude API key, added in Settings. The key is stored encrypted on your computer, outside the project. Each request sends your text, the reference images and views of the model to Anthropic, and is billed to that key.

**From Claude Desktop or another MCP client.** It needs no key in Century:

1. In Settings, open the section for using it from another MCP client and copy the configuration.
2. Paste it into the MCP server configuration of your client and restart it if required.
3. Keep the Blender MCP window open while you work. If it is closed, textures and shaders cannot be drawn and the tool asks you to open it.

## Request, review and correct

Describe the object, its measurements and its use. You can attach up to 16 images; a video provides up to 8 frames. The viewer shows the result with the same navigation as the editor.

To correct it, stay in the same conversation: a new version with the same name replaces the previous one in the scene and keeps its position. Each correction of a model creates another GLB file; delete the ones you do not need. Chats are stored in the editor data, not in the project or the game.

Request animations together with the model (“a fridge with a door that opens”). Then play them by name:

```js
node.playAnimation('Open')
```

Animations cannot be added to a GLB from elsewhere. Each Blender script has a limit of 180 seconds and can only model: it has no access to files, network or programs.

> **Not verified.** The connection was tested with a test MCP client, not inside Claude Desktop. Requests with a key were tested with simulated responses, not with the real API.
