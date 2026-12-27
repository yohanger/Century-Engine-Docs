---
title: "PhoneApi"
sidebar_position: 47
---

Acceso mediante `game.phone`: apps instaladas, app abierta y barra de estado. El widget de una app se diseña a 375 × 667 y sus primeros 20 px son de la barra de estado. Consulta [Móvil y PC](../../systems/devices.md).

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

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
