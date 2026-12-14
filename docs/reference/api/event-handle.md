---
title: "EventHandle"
sidebar_position: 35
---

Obtain this handle from game.event. The event is distinct from its scene-node handle. Page conditions and execution ownership determine which event can run. Do not use a handle as a saved record.

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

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
