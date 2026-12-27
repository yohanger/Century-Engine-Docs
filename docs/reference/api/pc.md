---
title: "PcApi"
sidebar_position: 48
---

Access through `game.pc`: programs, windows and files of the in-game computer. The screen measures 1024 × 768 and holds four windows; a fifth closes the one at the back. See [Phone and PC](../../systems/devices.md).

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
interface PcProgram {
  name?: string
  nameKey?: string
  icon?: string
  glyph?: string
  color?: string
  widget?: Ref<'uis'>
  width?: number
  height?: number
  badge?: number
}

interface PcFilesApi {
  add(path: string, options?: { text?: string; key?: string; image?: Ref<'textures'>; video?: string; app?: string }): void
  remove(path: string): boolean
  restore(path: string): boolean
  empty(): void
  open(path?: string): void
  exists(path: string): boolean
  list(folder?: string): string[]
  readonly trash: string[]
}

interface PcApi {
  readonly files: PcFilesApi
  app(id: string, options?: PcProgram): void
  remove(id: string): boolean
  badge(id: string, count: number): void
  open(id: string): void
  closeApp(id: string): boolean
  use(screen?: string): Promise<unknown>
  close(): boolean
  set(options: { time?: string; user?: string; wallpaper?: string }): void
  readonly isOpen: boolean
  readonly current: string
}
```
