---
title: "Mesh controls and light handles"
sidebar_position: 34
---

MeshControls is shared by Mesh and AnimationTree handles. The LightHandle is the light-specific API; its properties must respect the mobility of the actual node.

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
interface MeshControls {
  material: ResourceRef<'materials'>
  setMaterial(material: ResourceRef<'materials'>): void
  color: string
  roughness: number
  metallic: number
  opacity: number
}
interface LightHandle {
  on: boolean
  toggle(): boolean
  color: string
  energy: number
  range: number
  angle: number
  shadow: boolean
  readonly type: 'omni' | 'spot' | 'directional' | 'area'
  fadeTo(to: { energy?: number; color?: string; range?: number }, seconds?: number): Promise<void>
  turnOn(seconds?: number, to?: { energy?: number; color?: string; range?: number }): Promise<void>
  turnOff(seconds?: number): Promise<void>
}
```
