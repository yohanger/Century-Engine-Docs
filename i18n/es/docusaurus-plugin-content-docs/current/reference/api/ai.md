---
title: "AIApi"
sidebar_position: 51
---

Acceso mediante `game.ai`: sonidos y peligros que perciben los agentes, reservas de slots de interacción, planificación y trazas. Trabaja con los nodos [NPC](../nodes/npc.md) y [Smart Object](../nodes/smartObject.md).

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface WorldFact {
  readonly factId: string
  readonly kind: 'sound' | 'hazard'
  readonly position: Vec3
  readonly radius: number
  readonly emittedAt: number
  readonly ttlSeconds: number
  readonly sourceRef: string | null
  readonly payloadVersion: number
  readonly payload: any
}

interface AgentInfo {
  readonly key: string
  readonly bodyId: string
  readonly record: number
  readonly battler: string | null
}

interface AgentTraceEntry {
  readonly at: number
  readonly kind: string
  readonly [detail: string]: any
}

interface InteractionReservation {
  readonly objectId: string
  readonly slotKey: string
  readonly generation: number
  readonly agentId: string
  readonly token: string | number
  readonly phase: 'claimed' | 'inUse'
  readonly claimedAt: number
  readonly expiresAt: number
  readonly priority: number
}

interface InteractionSlotCandidate {
  readonly objectId: string
  readonly slotKey: string
  readonly definitionId: string
  readonly position: Vec3
  readonly occupiedBy: string | null
  readonly useSeconds: number
}

interface InteractionDefinitionInput {
  id: string
  actionTags?: string[]
  requiredAgentTags?: string[]
  conditions?: any[]
  consentPolicy?: string
  expectedDuration?: number
  resourceRefs?: string[]
  slots: { key: string; capabilities?: string[] }[]
}

interface InteractionInstanceInput {
  worldObjectId: string
  definitionId: string
  position: Vec3
  enabled?: boolean
  slots?: { key: string; position?: Vec3; capabilities?: string[] }[]
  data?: Record<string, any>
}

interface InteractionApi {
  define(input: InteractionDefinitionInput): any
  register(input: InteractionInstanceInput): any
  unregister(worldObjectId: string): void
  query(input: { center: Vec3; radius?: number; tags?: string[]; capabilities?: string[]; maxResults?: number }): InteractionSlotCandidate[]
  claim(input: { objectId: string; slotKey: string; agentId: string; token: string | number; priority?: number }): InteractionReservation | null
  beginUse(reservation: InteractionReservation): boolean
  renew(reservation: InteractionReservation, options?: { progress?: boolean }): boolean
  release(reservation: InteractionReservation): boolean
}

interface PlanOptions {
  start: Record<string, boolean>
  goal: { id: string; conditions: { key: string; value: boolean }[]; priority?: number }
  actions: { id: string; preconditions?: { key: string; value: boolean }[]; effects?: { key: string; value: boolean }[]; cost?: number; bindingKey?: string }[]
  limits?: { expansions?: number; states?: number; depth?: number }
}

interface PlanSession {
  readonly status: 'SOLVED' | 'PENDING' | 'NO_PLAN' | 'BUDGET_EXCEEDED'
  readonly plan: { actionId: string; fromKey: string; toKey: string }[] | null
  readonly expansions: number
}

interface PlanApi {
  begin(options: PlanOptions): PlanSession
  advance(session: PlanSession, budget?: number): PlanSession
  solve(options: PlanOptions): PlanSession
}

interface DirectorRequest { requestId: string; opportunityId: string; accepted: boolean; reason: string }

interface AIApi {
  emit(input: { kind: 'sound' | 'hazard'; position: Vec3; radius: number; ttlSeconds: number; factId?: string; sourceRef?: string; payload?: any }): WorldFact
  emitSound(position: Vec3, opts?: { radius?: number; ttlSeconds?: number; factId?: string }): WorldFact
  emitHazard(position: Vec3, opts?: { radius?: number; ttlSeconds?: number; factId?: string }): WorldFact
  readonly agents: AgentInfo[]
  trace(ref: string): AgentTraceEntry[]
  readonly interactions: InteractionApi
  readonly plan: PlanApi
  readonly director: { request(opportunity: { id: string; requestId?: string; phases?: string[]; minIntensity?: number; maxIntensity?: number }, options?: { permitted?: (opportunity: any) => boolean }): DirectorRequest }
}
```
