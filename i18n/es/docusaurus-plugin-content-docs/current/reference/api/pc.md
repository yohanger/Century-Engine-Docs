---
title: "PcApi"
sidebar_position: 48
---

Acceso mediante `game.pc`: programas, ventanas y archivos del ordenador del juego. La pantalla mide 1024 × 768 y admite cuatro ventanas; la quinta cierra la del fondo. Consulta [Móvil y PC](../../systems/devices.md).

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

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
