---
title: "Tipos de raycast y sensores"
sidebar_position: 32
---

Un raycast puede devolver null. La normal del impacto puede estar ausente. Un sensor pertenece al mundo activo y puede retirarse. Libera las suscripciones que ya no necesites.

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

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
