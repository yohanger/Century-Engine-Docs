---
title: "CameraApi"
sidebar_position: 12
---

Adquiere una concesión de cámara y libérala mediante una política explícita.

Acceso: `game.camera`. Estas firmas describen la declaración de scripting utilizada por las herramientas del editor. La disponibilidad en Runtime y el contexto válido del objetivo se verifican por separado.

```ts
acquire(cameraId: string): CameraLease | null
acquire(cameraId: string, options: CameraTransitionOptions): CameraLease | null
readonly active: { kind: 'camera3d' | 'timeline' | 'film' | 'pose'; id?: string; requested?: boolean; held?: boolean } | null
interface CameraTransitionOptions {
  seconds?: number
  ease?: 'linear' | 'inOut'
}
interface CameraReleaseOptions extends CameraTransitionOptions {
  to?: 'keep' | 'base' | 'camera3d' | 'previous' | 'pose'
  cameraId?: string
}
interface CameraLease {
  use(cameraId: string): boolean
  use(cameraId: string, options: CameraTransitionOptions): boolean
  release(options?: CameraReleaseOptions): boolean
}
```
