---
title: "EventHandle"
sidebar_position: 35
---

Se obtiene mediante game.event. El evento es distinto del handle de su nodo de escena. Las condiciones de página y la autoridad de ejecución determinan qué evento puede ejecutarse. No guardes un handle como registro persistente.

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface EventHandle {
  readonly id: string
  readonly name: string
  readonly node: any
  readonly position: Vec3
  erase(): void
  run(opts?: { page?: number }): Promise<boolean>
  stop(): number
  readonly isRunning: boolean
  readonly page: number
  readonly pages: number
  readonly held: boolean
  selfSwitch(ch: 'A' | 'B' | 'C' | 'D'): boolean
  setSelfSwitch(ch: 'A' | 'B' | 'C' | 'D', value?: boolean): void
}
```
