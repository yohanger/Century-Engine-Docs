---
title: "Raycast and sensor types"
sidebar_position: 32
---

A raycast can return null. A hit normal may be absent. A sensor belongs to the active world and can be removed. Dispose subscriptions that are no longer needed.

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
interface Hit {
  point: Vec3
  normal: Vec3 | null
  distance: number
  node?: NodeHandle
  kind: 'solid' | 'trigger'
  trigger?: TriggerInfo
}
interface RayOptions {
  layers?: string | number | (string | number)[]
  tags?: string | string[]
  ignore?: NodeLike | NodeLike[]
  triggers?: boolean
}
interface SensorOptions {
  from: NodeLike
  range?: number
  fov?: number
  targets?: {
    tags?: string | string[]
    layers?: string | number | (string | number)[]
    nodes?: NodeLike | NodeLike[]
  }
  lineOfSight?: boolean
  hearRange?: number
  memory?: number
  interval?: number
  eye?: Vec3
  targetHeight?: number
  enabled?: boolean
}
interface Detection {
  id: string
  name: string
  node?: NodeHandle
  distance: number
  angle: number
  visible: boolean
  heard: boolean
  lastSeen: number
  position: Vec3
}
interface Sensor {
  enabled: boolean
  range: number
  fov: number
  hearRange: number
  memory: number
  readonly detections: Detection[]
  readonly nearest: Detection | null
  readonly count: number
  sees(who?: NodeLike): boolean
  detects(who?: NodeLike): boolean
  on(event: 'detected' | 'lost', fn: (d: Detection) => void): () => void
  on(event: 'update', fn: (all: Detection[]) => void): () => void
  pulse(): void
  remove(): void
}
```
