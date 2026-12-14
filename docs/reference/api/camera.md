---
title: "CameraApi"
sidebar_position: 12
---

Acquire a camera lease and release it with an explicit policy.

Access: `game.camera`. These signatures describe the scripting declaration used for editor tooling. Runtime support and valid target context must be checked separately.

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
