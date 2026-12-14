---
title: "VariablesApi"
sidebar_position: 8
---

Opera sobre variables de proyecto por nombre o ID y valores de lista.

Acceso: `game.variables`. Estas firmas describen la declaración de scripting utilizada por las herramientas del editor. La disponibilidad en Runtime y el contexto válido del objetivo se verifican por separado.

```ts
get(x: Ref<'variables'>): any
set(x: Ref<'variables'>, value: any): any
add(x: Ref<'variables'>, n?: any): any
name(id: number): string
id(name: string): number
readonly names: string[]
all(): Record<string, any>
reset(): void
push(x: Ref<'variables'>, value: any): number
pop(x: Ref<'variables'>): any
shift(x: Ref<'variables'>): any
unshift(x: Ref<'variables'>, value: any): number
insert(x: Ref<'variables'>, index: number, value: any): number
removeAt(x: Ref<'variables'>, index: number): any
remove(x: Ref<'variables'>, value: any): boolean
at(x: Ref<'variables'>, index: number): any
setAt(x: Ref<'variables'>, index: number, value: any): number
length(x: Ref<'variables'>): number
clear(x: Ref<'variables'>): void
includes(x: Ref<'variables'>, value: any): boolean
indexOf(x: Ref<'variables'>, value: any): number
shuffle(x: Ref<'variables'>): void
sort(x: Ref<'variables'>): void
reverse(x: Ref<'variables'>): void
join(x: Ref<'variables'>, separator?: string): string
sum(x: Ref<'variables'>): number
min(x: Ref<'variables'>): number
max(x: Ref<'variables'>): number
random(x: Ref<'variables'>): any
```
