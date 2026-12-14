---
title: "Animation Tree scripting"
sidebar_position: 33
---

Resolve parameter identity and declared type before writing. A binding is an existing authority; overrideBinding is not a generic permission to ignore ownership. Motion describes the event participant, not an arbitrary world object.

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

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
