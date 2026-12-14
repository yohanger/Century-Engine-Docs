---
title: "Declaraciones de cuerpos físicos y agua"
sidebar_position: 40
---

Solo declaración: la fachada Game inspeccionada no acredita la disponibilidad de game.water. No utilices esta interfaz histórica como punto de entrada verificado. Prefiere los cuerpos nativos y el flujo vigente de recipientes.

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface WaterSample {
  surface: number
  flowX: number
  flowZ: number
  edge: number
  name: string
  color: string
  deepColor: string
  clarity: number
}
interface FloatOptions {
  density?: number
  drag?: number
  tilt?: number
  current?: number
  sink?: number
}
interface BodyOptions extends FloatOptions {
  shape?: 'box' | 'sphere' | 'capsule'
  mass?: number
  friction?: number
  bounce?: number
  vel?: Vec3
  float?: boolean
}
interface Body {
  readonly node: string
  readonly state: 'air' | 'floating' | 'sunk' | 'ground'
  readonly floating: boolean
  readonly mass: number
  density: number
  readonly velocity: Vec3
  readonly position: Vec3
  push(impulse: Vec3, at?: Vec3): void
  applyForce(force: Vec3, at?: Vec3): void
  setVelocity(v: Vec3): void
  teleport(x: number, y: number, z: number): void
  stop(): void
}
interface Floater {
  readonly node: string
  readonly state: 'air' | 'floating' | 'sunk' | 'ground'
  readonly floating: boolean
  density: number
  readonly velocity: Vec3
  readonly position: Vec3
  stop(): void
}
interface SplashOptions {
  power?: number
  y?: number
  color?: string
  drops?: number
}
interface WaterApi {
  at(x: number, z: number): WaterSample | null
  height(x: number, z: number): number | null
  splash(x: number, z: number, opts?: SplashOptions): boolean
  ripple(x: number, z: number, amp?: number): void
  float(node: NodeLike, opts?: FloatOptions): Floater & Body
  unfloat(node: NodeLike): void
  readonly floaters: Floater[]
}
```
