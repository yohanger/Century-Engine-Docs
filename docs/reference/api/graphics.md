---
title: "GraphicsApi"
sidebar_position: 9
---

Select a renderer configuration, quality and resolution scale.

Access: `game.graphics`. These signatures describe the scripting declaration used for editor tooling. Runtime support and valid target context must be checked separately.

```ts
renderer: 'forward' | 'mobile' | 'compat'
readonly renderers: { id: string; name: string }[]
quality: 'alto' | 'medio' | 'bajo'
resolutionScale: number
readonly settings: GraphicsSettings
set(patch: Partial<GraphicsSettings>): void
reset(): void
```
