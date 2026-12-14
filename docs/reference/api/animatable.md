---
title: "Animatable"
sidebar_position: 43
---

The declaration is inherited by NodeHandle and ViewModelSlot. A valid target and an applicable animation resource are required.

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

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
