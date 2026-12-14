---
title: "Animatable"
sidebar_position: 43
---

La declaración es heredada por NodeHandle y ViewModelSlot. Se requiere un objetivo válido y un recurso de animación aplicable.

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface Animatable {
  playAnimation(clip: string, opts?: AnimationOptions): AnimationHandle
  stopAnimation(clip?: string, opts?: { reset?: boolean; layer?: string }): void
  pauseAnimation(clip?: string): void
  resumeAnimation(clip?: string): void
  isAnimating(clip?: string): boolean
  readonly animations: AnimationHandle[]
}
```
