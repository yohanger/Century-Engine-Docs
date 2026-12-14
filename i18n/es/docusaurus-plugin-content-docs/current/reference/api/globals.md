---
title: "Globales del contexto de script"
sidebar_position: 44
---

Son declaraciones para las herramientas de autoría. No todos los contextos proporcionan los mismos globales: los scripts de nodo tienen un nodo propietario y los scripts de eventos tienen contexto de evento. Prefiere game.wait para esperas narrativas; libera temporizadores y suscripciones propios en el ciclo de vida.

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
declare const game: LF.Game
declare const node: LF.NodeScriptHandle
declare const event: LF.EventHandle
declare const args: any[]
interface Console { log(...a: any[]): void; warn(...a: any[]): void; error(...a: any[]): void; info(...a: any[]): void }
declare var console: Console
declare function setTimeout(fn: (...a: any[]) => void, ms?: number, ...a: any[]): number
declare function clearTimeout(id?: number): void
declare function setInterval(fn: (...a: any[]) => void, ms?: number, ...a: any[]): number
declare function clearInterval(id?: number): void
declare const performance: { now(): number }
```
