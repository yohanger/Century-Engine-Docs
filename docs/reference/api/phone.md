---
title: "PhoneApi"
sidebar_position: 47
---

Access through `game.phone`: installed apps, open app and status bar. App widgets are designed at 375 × 667 and the first 20 px belong to the status bar. See [Phone and PC](../../systems/devices.md).

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
interface PhoneApp {
  name?: string
  nameKey?: string
  icon?: string
  glyph?: string
  color?: string
  widget?: Ref<'uis'>
  statusBar?: 'light' | 'dark'
  dock?: boolean
  badge?: number
}

interface PhoneApi {
  app(id: string, options?: PhoneApp): void
  remove(id: string): boolean
  badge(id: string, count: number): void
  open(id?: string): Promise<unknown>
  home(): void
  close(): boolean
  set(options: { time?: string; carrier?: string; battery?: number; wallpaper?: string }): void
  readonly isOpen: boolean
  readonly current: string
}
```
