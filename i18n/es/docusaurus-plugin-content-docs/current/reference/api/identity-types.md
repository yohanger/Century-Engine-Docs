---
title: "Identidad y referencias"
sidebar_position: 30
---

El editor amplía ProjectNames con identificadores del proyecto. Un nombre se resuelve al utilizarlo; una cadena no acredita que exista el recurso. Vec3 es una tupla de tres números.

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface ProjectNames {}
type Ref<K extends string> = (K extends keyof ProjectNames ? ProjectNames[K] : never) | (string & {}) | number
type ResourceRef<K extends string> = (K extends keyof ProjectNames ? ProjectNames[K] : never) | (string & {})
type Vec3 = [number, number, number]
type NodeLike = Ref<'nodes'> | { id: string } | { name: string }
type RouteStep = string | [string, ...any[]] | { c: string; p?: object }
```
