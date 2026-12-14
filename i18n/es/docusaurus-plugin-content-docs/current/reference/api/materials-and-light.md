---
title: "Controles de Mesh y handles de luz"
sidebar_position: 34
---

MeshControls se comparte entre los handles de Mesh y AnimationTree. LightHandle es la API específica de luz; sus propiedades deben respetar la movilidad del nodo real.

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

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
