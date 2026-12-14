---
title: "Políticas de salida de cámara"
sidebar_position: 38
---

La finalización natural, parada, salto e interrupción tienen políticas distintas. Una política de cámara específica requiere ID de escena y de cámara. No presupongas retorno automático al jugador.

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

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
