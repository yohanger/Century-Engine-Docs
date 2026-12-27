---
title: "TruitchApi"
sidebar_position: 49
---

Acceso mediante `game.truitch`: la app ficticia de directos del PC del juego. No se conecta a ningún servicio de internet. Consulta [Móvil y PC](../../systems/devices.md).

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface TruitchStream {
  channel?: string; title?: string; titleKey?: string; category?: string; tags?: string[]
  video?: string
  image?: Ref<'textures'>
  avatar?: Ref<'textures'>
  viewers?: number; followers?: number; loop?: boolean; muted?: boolean; following?: boolean
}

interface TruitchApi {
  live(options?: TruitchStream): void
  set(options: TruitchStream): void
  end(): void
  play(): void
  pause(): void
  chat(user: string, text: string, options?: { key?: string; color?: string; badge?: 'broadcaster' | 'mod' | 'vip' | 'sub' }): number
  event(text: string, options?: { key?: string }): number
  channel(name: string, options?: { avatar?: Ref<'textures'>; live?: boolean } | null): void
  clear(): void
  open(options?: { max?: boolean }): void
  close(): boolean
  list(): { id: number; user: string; text: string }[]
  readonly isLive: boolean
  readonly isPlaying: boolean
  readonly viewers: number
  readonly following: boolean
}
```
