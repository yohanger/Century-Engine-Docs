---
title: "LevelApi / SceneApi"
sidebar_position: 19
---

Inspect the current scene and its gameplay rule properties.

Access: `game.level / game.scene`. These signatures describe the scripting declaration used for editor tooling. Runtime support and valid target context must be checked separately.

```ts
interface LevelApi {
  readonly name: string
  canRun: boolean
  canCrouch: boolean
  canJump: boolean
  speedScale: number
  gravityScale: number
  canSwim: boolean
  canDive: boolean
}
interface SceneApi { readonly name: string }
```
