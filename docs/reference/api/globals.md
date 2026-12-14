---
title: "Script context globals"
sidebar_position: 44
---

These are declarations for authoring tools. Not all contexts provide the same globals: node scripts have a node owner, event scripts have event context. Prefer game.wait for narrative delays; use lifecycle cleanup for owned timers and subscriptions.

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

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
