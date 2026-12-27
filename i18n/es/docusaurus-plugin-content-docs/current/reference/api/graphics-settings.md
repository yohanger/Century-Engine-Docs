---
title: "GraphicsSettings"
sidebar_position: 42
---

El objeto de ajustes describe la configuración del renderizador. La firma de índice no garantiza que se acepten propiedades arbitrarias.

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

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
