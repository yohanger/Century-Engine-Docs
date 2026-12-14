---
title: "CameraShakeApi"
sidebar_position: 13
---

Control a registered camera shake node.

Access: `game.cameraShake`. These signatures describe the scripting declaration used for editor tooling. Runtime support and valid target context must be checked separately.

```ts
play(node: NodeLike, opts?: { intensity?: number }): boolean
stop(node: NodeLike): boolean
setIntensity(node: NodeLike, intensity: number): boolean
isPlaying(node: NodeLike): boolean
```
