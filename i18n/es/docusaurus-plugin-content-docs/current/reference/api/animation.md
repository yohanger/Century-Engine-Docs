---
title: "AnimationApi"
sidebar_position: 11
---

Controla la reproducción e inspecciona handles de animación.

Acceso: `game.animation`. Estas firmas describen la declaración de scripting utilizada por las herramientas del editor. La disponibilidad en Runtime y el contexto válido del objetivo se verifican por separado.

```ts
play(node: NodeLike | undefined, clip: string, opts?: AnimationOptions): AnimationHandle
stop(node?: NodeLike, clip?: string, opts?: { reset?: boolean; layer?: string }): number
isPlaying(node?: NodeLike, clip?: string): boolean
active(node?: NodeLike): AnimationHandle[]
list(): string[]
modelClips(node?: NodeLike): string[]
has(clip: string): boolean
duration(clip: string): number
stopAll(): void

interface AnimationOptions {
  loop?: boolean
  speed?: number
  fade?: number
  from?: number
  additive?: boolean
  layer?: string
  weight?: number
  mask?: string | string[]
}
interface AnimationHandle {
  readonly clip: string
  readonly time: number
  readonly duration: number
  speed: number
  loop: boolean
  readonly playing: boolean
  readonly paused: boolean
  readonly finished: boolean
  pause(): void
  resume(): void
  seek(seconds: number): void
  stop(reset?: boolean): void
  readonly layer: string
  weight: number
  readonly done: Promise<{ stopped: boolean; clip: string }>
}
```
