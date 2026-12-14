---
title: "GraphicsApi"
sidebar_position: 9
---

Selecciona configuración gráfica, calidad y escala de resolución.

Acceso: `game.graphics`. Estas firmas describen la declaración de scripting utilizada por las herramientas del editor. La disponibilidad en Runtime y el contexto válido del objetivo se verifican por separado.

```ts
renderer: 'forward' | 'mobile' | 'compat'
readonly renderers: { id: string; name: string }[]
quality: 'alto' | 'medio' | 'bajo'
resolutionScale: number
readonly settings: GraphicsSettings
set(patch: Partial<GraphicsSettings>): void
reset(): void
```
