---
title: "DatabaseBattle"
sidebar_position: 50
---

Acceso mediante `game.battle`. Ejecuta combates con personajes y enemigos de Database. El comando de evento equivalente es [Combate de Database](../events/databaseBattle.md).

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface DatabaseBattleStatus {
  turn: number
  advantage: 'party' | 'enemy' | null
  mode: 'turn' | 'active' | 'wait'
  view: 'front' | 'side'
  waiting: boolean
  members: {id:number;instanceId?:string;name:string;enemy:boolean;alive:boolean;escaped:boolean;hp:number;mp:number;tp:number}[]
}

interface DatabaseBattleResult {
  turn: number
  outcome: 'victory' | 'defeat' | null
  results: {ok:boolean;text:string;events:number[]}[]
  rewards: {gold:number;exp:number;drops:{kind:string;id:number}[]}[]
}

interface DatabaseBattle {
  start(enemies: (Battler | {enemyInstance:string})[], options?: {members?:Ref<'actors'>[];preemptive?:number;surprise?:number;visuals?:Record<string,string>}): DatabaseBattleStatus
  status(): DatabaseBattleStatus | null
  readonly result: DatabaseBattleResult | null
  queue(actor: Ref<'actors'>, action: {skill?:Ref<'skills'>;item?:Ref<'items'>;guard?:boolean;attack?:boolean;target?:Ref<'actors'>|{enemyInstance:string}}): boolean
  nextTurn(): Promise<DatabaseBattleResult>
  wait(enabled?:boolean): void
  end(): boolean
}
```
