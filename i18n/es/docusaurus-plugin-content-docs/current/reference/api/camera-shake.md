---
title: "CameraShakeApi"
sidebar_position: 13
---

Controla un nodo Camera Shake registrado.

Acceso: `game.cameraShake`. Estas firmas describen la declaración de scripting utilizada por las herramientas del editor. La disponibilidad en Runtime y el contexto válido del objetivo se verifican por separado.

```ts
play(node: NodeLike, opts?: { intensity?: number }): boolean
stop(node: NodeLike): boolean
setIntensity(node: NodeLike, intensity: number): boolean
isPlaying(node: NodeLike): boolean
```
