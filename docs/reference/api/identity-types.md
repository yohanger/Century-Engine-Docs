---
title: "Identity and references"
sidebar_position: 30
---

The editor augments ProjectNames with project-specific identifiers. A name is resolved when used; a string does not establish the existence of a resource. Vec3 is a three-number tuple.

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
interface ProjectNames {}
type Ref<K extends string> = (K extends keyof ProjectNames ? ProjectNames[K] : never) | (string & {}) | number
type ResourceRef<K extends string> = (K extends keyof ProjectNames ? ProjectNames[K] : never) | (string & {})
type Vec3 = [number, number, number]
type NodeLike = Ref<'nodes'> | { id: string } | { name: string }
type RouteStep = string | [string, ...any[]] | { c: string; p?: object }
```
