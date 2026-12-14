---
title: "Scripting de Animation Tree"
sidebar_position: 33
---

Resuelve la identidad y el tipo declarado antes de escribir un parámetro. Un binding es una autoridad existente; overrideBinding no es un permiso genérico para ignorarla. Motion describe al participante del evento, no a un objeto arbitrario.

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
type AnimationTreeValue = number | boolean | string | [number, number] | Vec3
interface AnimationTreeParameter {
  readonly id: string
  readonly path: string
  readonly name: string
  readonly type: 'number' | 'integer' | 'bool' | 'trigger' | 'string' | 'vec2' | 'vec3' | 'node'
  readonly default: AnimationTreeValue
  readonly value: AnimationTreeValue
  readonly min: number
  readonly max: number
}
interface EventAnimationMotion {
  readonly speed: number
  readonly velocity: [number, number]
  readonly worldVelocity: [number, number, number]
  readonly worldDirection: [number, number, number]
  readonly worldDisplacement: [number, number, number]
  readonly localVelocity: [number, number]
  readonly direction: [number, number]
  readonly localDirection: [number, number]
  readonly moving: number
  readonly angularVelocity: number
  readonly turning: number
  readonly jumpStarted: number
  readonly jumping: number
  readonly verticalVelocity: number
  readonly landed: number
}
interface EventAnimationMotionBinding {
  tree?: string
  target: string
  kind: 'parameter' | 'oneShot'
  source: 'speed' | 'velocity' | 'worldVelocity' | 'worldDirection' | 'worldDisplacement' | 'localVelocity' | 'direction' | 'localDirection' | 'moving' | 'angularVelocity' | 'turning' | 'jumpStarted' | 'jumping' | 'verticalVelocity' | 'landed'
  component?: '' | 'x' | 'y' | 'z'
  scale?: number
  min?: number | null
  max?: number | null
}
interface EventAnimationMotionBindingState extends EventAnimationMotionBinding {
  readonly active: boolean
}
interface AnimationTreeControls {
  is_valid(): boolean
  readonly treeActive: boolean
  listBlendTrees(): { id: string; name: string }[]
  getMainBlendTree(): string | null
  getActiveBlendTree(): string | null
  setActiveBlendTree(id: string): boolean
  resetToMainBlendTree(): boolean
  setFloat(ref: string, value: number, overrideBinding?: boolean): boolean
  getFloat(ref: string): number | undefined
  setInteger(ref: string, value: number, overrideBinding?: boolean): boolean
  getInteger(ref: string): number | undefined
  setBool(ref: string, value: boolean, overrideBinding?: boolean): boolean
  getBool(ref: string): boolean | undefined
  setTrigger(ref: string): boolean
  resetTrigger(ref: string): boolean
  listParameters(): AnimationTreeParameter[]
  getParameter(ref: string): AnimationTreeValue | undefined
  setParameter(ref: string, value: AnimationTreeValue, overrideBinding?: boolean): boolean
  setTreeActive(active: boolean): boolean
  fire(ref: string): boolean
  abort(ref: string): boolean
  playState(state: string, machine?: string): boolean
  crossFadeState(state: string, seconds: number, machine?: string): boolean
  travel(ref: string, state: string): boolean
  getState(ref?: string): string | undefined
  bindParameter(ref: string, variable: number, overrideBinding?: boolean): boolean
  unbindParameter(ref: string): boolean
  getMotion(): EventAnimationMotion | undefined
  listMotionBindings(): EventAnimationMotionBindingState[]
  setMotionBinding(binding: EventAnimationMotionBinding, overrideBinding?: boolean): boolean
  setMotionBindingActive(ref: string, active: boolean, overrideBinding?: boolean): boolean
}
```
