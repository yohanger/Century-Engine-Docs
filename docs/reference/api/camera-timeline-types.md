---
title: "Timeline camera exit policy"
sidebar_position: 38
---

Natural completion, stop, skip and interruption have separate policies. A specific camera policy requires a scene and camera ID. Do not assume automatic return to a player camera.

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
interface TimelineCameraExitPolicy {
  to: 'keep' | 'camera3d' | 'previous' | 'pose' | 'base'
  sceneId?: string
  cameraId?: string
}
interface TimelineCameraExit {
  natural?: TimelineCameraExitPolicy
  stop?: TimelineCameraExitPolicy
  skip?: TimelineCameraExitPolicy
  interrupted?: TimelineCameraExitPolicy
}
```
