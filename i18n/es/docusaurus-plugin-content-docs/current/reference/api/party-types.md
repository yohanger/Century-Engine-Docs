---
title: "Party y Battler"
sidebar_position: 37
---

Party almacena progreso en ejecución, no las definiciones estáticas de Database. La identidad de instancia de enemigo difiere de su registro fuente. Una llave puede usar inventario sin requerir combate.

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface Battler {
  readonly id: number
  name: string
  nickname: string
  level: number
  exp: number
  hp: number
  mp: number
  tp: number
  readonly mhp: number
  readonly mmp: number
  readonly atk: number
  readonly def: number
  readonly mat: number
  readonly mdf: number
  readonly agi: number
  readonly luk: number
  readonly skills: number[]
  readonly states: number[]
  readonly alive: boolean
}

interface Party {
  gold: number
  members: number[]
  count(kind: 'items' | 'weapons' | 'armors', x: Ref<'items' | 'weapons' | 'armors'>): number
  has(kind: 'items' | 'weapons' | 'armors', x: Ref<'items' | 'weapons' | 'armors'>, n?: number): boolean
  gain(kind: 'items' | 'weapons' | 'armors', x: Ref<'items' | 'weapons' | 'armors'>, n?: number): number
  set(kind: 'items' | 'weapons' | 'armors', x: Ref<'items' | 'weapons' | 'armors'>, n: number): number
  clearInventory(kind?: 'items' | 'weapons' | 'armors'): void
  list(kind?: 'items' | 'weapons' | 'armors'): { kind: string; id: number; name: string; count: number }[]
  addGold(n: number): number
  join(actor: Ref<'actors'>): Battler
  leave(actor: Ref<'actors'>): void
  battler(actor: Ref<'actors'> | { enemy: Ref<'enemies'> } | { enemyInstance: string }): Battler
  enemy(x: Ref<'enemies'>): Battler & { readonly instanceId: string }
  spawnEnemy(x: Ref<'enemies'>): Battler & { readonly instanceId: string }
  enemyInstance(instanceId: string): Battler & { readonly instanceId: string }
  removeEnemy(instanceId: string): boolean
  claimEnemyReward(instanceId: string): {gold:number; drops:{kind:string;id:number}[]; exp:number} | null
  setLevel(actor: Ref<'actors'>, level: number): any
  gainExp(actor: Ref<'actors'>, n: number): any
  equip(actor: Ref<'actors'>, slot: number, item: Ref<'weapons' | 'armors'> | 0): void
  weaponAction(actor: Ref<'actors'>, target?: Ref<'actors'> | { enemy: Ref<'enemies'> } | { enemyInstance: string }): any
  addState(actor: Ref<'actors'>, state: Ref<'states'>, chance?: number): boolean
  removeState(actor: Ref<'actors'>, state: Ref<'states'>): boolean
  tick(target?: Ref<'actors'> | { enemy: Ref<'enemies'> } | { enemyInstance: string }): [string, number][]
  recoverAll(): void
  stepStates(target?: Ref<'actors'> | { enemyInstance: string }, steps?: number): void
  applyFloorDamage(amount: number, target?: Ref<'actors'> | { enemyInstance: string }): void
  encounterChance(basePercent: number): number
  menuCommands(): {id:string;label:string}[]
  itemCategories(): string[]
  useItem(item: Ref<'items'>, target?: Ref<'actors'> | { enemy: Ref<'enemies'> } | { enemyInstance: string }, user?: Ref<'actors'> | null, context?: 'event' | 'menu' | 'battle'): any
  runEvents(result: { events?: number[] }): Promise<void>
  useSkill(skill: Ref<'skills'>, user: Ref<'actors'> | { enemy: Ref<'enemies'> } | { enemyInstance: string }, target?: Ref<'actors'> | { enemy: Ref<'enemies'> } | { enemyInstance: string }, options?: {attack?:boolean;context?:'event'|'menu'|'battle'}): any
  term(key: string): string
  quest(x: Ref<'quests'>): { id: number; name: string; status: 'none' | 'active' | 'done' | 'failed'; done: number[]; total: number }
  setQuest(x: Ref<'quests'>, action: 'start' | 'objective' | 'complete' | 'fail' | 'reset', objective?: number): any
  collect(doc: Ref<'lore'>, on?: boolean): void
}
```
