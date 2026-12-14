---
title: "LevelApi / SceneApi"
sidebar_position: 19
---

Consulta la escena actual y sus propiedades de reglas de gameplay.

Acceso: `game.level / game.scene`. Estas firmas describen la declaración de scripting utilizada por las herramientas del editor. La disponibilidad en Runtime y el contexto válido del objetivo se verifican por separado.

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
