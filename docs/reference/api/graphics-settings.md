---
title: "GraphicsSettings"
sidebar_position: 42
---

The graphics settings object describes renderer configuration. The index signature is not a guarantee that arbitrary property names are accepted.

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
interface GraphicsSettings {
  psx: boolean
  psxHeight: 0 | 240 | 480
  psxSnap: 0 | 1 | 2 | 3 | 4
  psxAffine: boolean
  renderLines: 0 | 360 | 480 | 600 | 720
  lightWater: boolean
  [key: string]: any
}
```
