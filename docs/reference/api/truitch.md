---
title: "TruitchApi"
sidebar_position: 49
---

Access through `game.truitch`: the fictional streaming app of the in-game PC. It does not connect to any internet service. See [Phone and PC](../../systems/devices.md).

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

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
